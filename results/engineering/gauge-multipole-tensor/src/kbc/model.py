"""KBC-Net: pair network on the O(N) support of pairs.py with a closed geometric solver (krein.py).

Block (pre-normalised residual, the same module list as the dense baseline):
  triangle product outgoing, incoming (Law 1); pivot triangle attention starting, ending (Law 3); transition.
Pair condensation after block 1 (Law 3): node codes a_i, b_i = unit-norm learned pooling of the denoised sample
modes over the active edges; cells of 4 vertices; 4 sorted projections with a +-16 window give candidate cell
pairs; pairs with kappa (<a, b> - mu) > 0 that are in the top 8 of both cells open dynamic edge slots.
Output (Law 4): distances and weights on active edges and pivot pairs -> spectral start -> T_sm Guttman steps.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

import mlx.core as mx
import mlx.nn as nn
from mlx.utils import tree_flatten

from . import krein as Kr
from .pairs import Support, build_support, factors, transpose, triangle_product

K_DYN, K_CHORD, K_WIN = 8, 8, 16
HALF_WIN = 8
CELL = 4
N_PHASE = 12


@dataclass
class KBCConfig:
    n_in: int = 20
    c_m: int = 4
    r_s: int = 32                  # sample modes kept by the 64 x 64 sample decomposition
    C: int = 64
    L: int = 6
    p: int = 24
    heads: int = 4
    Kt: int = 8
    eps_rel: float = 1e-2          # ridge of the cross factorisation, relative to the mean squared singular value
    eps_krein: float = 1e-2
    c_code: int = 4
    probes: int = 4
    scan: int = 16
    T_sm: int = 6
    r_min: float = 1.0
    r_rep: float = 1.15
    contact_cut: float = 10.0
    ckpt_min_N: int = 200          # training: recompute every second block at and above this size
    use_condense: bool = True
    use_triatt: bool = True
    use_smacof: bool = True
    use_krein: bool = True
    use_sparse: bool = True
    name: str = "KBC-Full"


VARIANTS = {
    "KBC-Full": {},
    "KBC-NoCondense": dict(use_condense=False),
    "KBC-NoTriAtt": dict(use_triatt=False),
    "KBC-NoSMACOF": dict(use_smacof=False),
    "KBC-NoKreinMDS": dict(use_krein=False),
    "KBC-NoSparse": dict(use_sparse=False, use_condense=False),
}


def variant(name: str, **kw) -> KBCConfig:
    return replace(KBCConfig(), name=name, **{**VARIANTS[name], **kw})


def pointwise(fn, *xs, lean=False, chunk=4096):
    """Apply an entrywise map; in lean mode in node chunks with immediate evaluation."""
    N = xs[0].shape[0]
    if not lean or N <= chunk:
        return fn(*xs)
    out = []
    for a in range(0, N, chunk):
        out.append(fn(*(x[a:a + chunk] for x in xs)))
        mx.eval(out[-1])
    if isinstance(out[0], tuple):
        return tuple(mx.concatenate([o[k] for o in out]) for k in range(len(out[0])))
    return mx.concatenate(out)


class SLRTriangle(nn.Module):
    """Gated triangle product on the support (Laws 1 and 2)."""

    def __init__(self, cfg, outgoing=True):
        super().__init__()
        c = cfg.C
        self.outgoing, self.eps = outgoing, cfg.eps_rel
        self.norm = nn.LayerNorm(c)
        self.ap, self.ag, self.bp, self.bg = (nn.Linear(c, c) for _ in range(4))
        self.onorm = nn.LayerNorm(c)
        self.out = nn.Linear(c, c)
        self.gate = nn.Linear(c, c)

    def _ab(self, h):
        hn = self.norm(h)
        return mx.sigmoid(self.ag(hn)) * self.ap(hn), mx.sigmoid(self.bg(hn)) * self.bp(hn)

    def _res(self, h, x):
        return h + mx.sigmoid(self.gate(self.norm(h))) * self.out(self.onorm(x))

    def __call__(self, h, sup, lean=False):
        a, b = pointwise(self._ab, h, lean=lean)
        if not self.outgoing:
            a, b = transpose(a, sup), transpose(b, sup)
        if lean:
            mx.eval(a, b)
            xs = []
            for c0 in range(0, a.shape[-1], 4):
                xs.append(triangle_product(a[..., c0:c0 + 4], b[..., c0:c0 + 4], sup, self.eps))
                mx.eval(xs[-1])
            x = mx.concatenate(xs, axis=-1)
            mx.eval(x)
        else:
            x = triangle_product(a, b, sup, self.eps)
        return pointwise(self._res, h, x, lean=lean)


class PivotAttention(nn.Module):
    """Triangle attention around the starting node. Query (i, j) attends to pairs (i, k), k in the selected
    shared sparse partners of (i, j) and the p pivots, with bias b(Z_jk). The ending-node version runs on Z^T.
    Keys and values of one vertex i are shared by all of its queries."""

    def __init__(self, cfg, starting=True):
        super().__init__()
        c = cfg.C
        self.starting, self.h, self.ch = starting, cfg.heads, c // cfg.heads
        self.norm = nn.LayerNorm(c)
        self.q = nn.Linear(c, c, bias=False)
        self.k = nn.Linear(c, c, bias=False)
        self.v = nn.Linear(c, c, bias=False)
        self.b = nn.Linear(c, cfg.heads, bias=False)
        self.g = nn.Linear(c, c)
        self.o = nn.Linear(c, c)

    def _split(self, x):
        n, m, _ = x.shape
        return x.reshape(n, m, self.h, self.ch).transpose(0, 2, 1, 3)

    def _nodes(self, hn, bias, sup, a, e):
        """Outputs for pivot columns and active edges of the vertices a..e."""
        p, K = sup.p, sup.K
        x = hn[a:e]
        n = x.shape[0]
        kv = mx.concatenate([x[:, 2 * p:], x[:, :p]], axis=1)                        # keys: sparse slots, pivots
        qs = mx.concatenate([x[:, :p], x[:, 2 * p:]], axis=1)                        # queries: pivots, edges
        nb, ok = sup.nbr[a:e], sup.valid[a:e]
        low = -1e9
        bE = bias[nb[:, :, None], 2 * p + sup.slot[a:e]]                             # (n, K, K, h): b(Z_jk)
        same = mx.eye(K, dtype=mx.bool_)[None]
        bE = mx.where((sup.inc[a:e] | (same & ok[:, :, None]))[..., None], mx.where(same[..., None], 0.0, bE), low)
        bEP = bias[nb, :p]                                                            # (n, K, p, h)
        bPS = mx.where(ok[:, :, None, None], bias[nb, p:2 * p], low).transpose(0, 2, 1, 3)   # (n, p, K, h)
        bPP = mx.broadcast_to(bias[sup.piv, :p][None], (n, p, p, self.h))
        m = mx.concatenate([mx.concatenate([bPS, bPP], axis=2), mx.concatenate([bE, bEP], axis=2)], axis=1)
        o = mx.fast.scaled_dot_product_attention(self._split(self.q(qs)), self._split(self.k(kv)),
                                                 self._split(self.v(kv)), scale=self.ch ** -0.5,
                                                 mask=m.transpose(0, 3, 1, 2))
        o = o.transpose(0, 2, 1, 3).reshape(n, p + K, -1)
        return self.o(mx.sigmoid(self.g(qs)) * o)

    def _rows(self, hn, bias, sup):
        """Outputs for the pivot rows (I_q, j): keys (I_q, I_r)."""
        p = sup.p
        q = hn[:, p:2 * p].transpose(1, 0, 2)                                        # (p, N, C)
        kv = hn[sup.piv, :p]
        m = bias[:, :p].transpose(2, 0, 1)[None]                                     # (1, h, N, p)
        o = mx.fast.scaled_dot_product_attention(self._split(self.q(q)), self._split(self.k(kv)),
                                                 self._split(self.v(kv)), scale=self.ch ** -0.5, mask=m)
        o = o.transpose(0, 2, 1, 3).reshape(p, hn.shape[0], -1)
        return self.o(mx.sigmoid(self.g(q)) * o).transpose(1, 0, 2)

    def __call__(self, h, sup, lean=False):
        if not self.starting:
            h = transpose(h, sup)
        p, N = sup.p, sup.N
        hn = pointwise(self.norm, h, lean=lean)
        bias = self.b(hn)
        if lean:
            mx.eval(hn, bias)
            parts = []
            for a in range(0, N, 2048):
                parts.append(self._nodes(hn, bias, sup, a, min(N, a + 2048)))
                mx.eval(parts[-1])
            o = mx.concatenate(parts)
        else:
            o = self._nodes(hn, bias, sup, 0, N)
        r = self._rows(hn, bias, sup)
        out = h + mx.concatenate([o[:, :p], r, o[:, p:] * sup.valid[..., None]], axis=1)
        if lean:
            mx.eval(out)
        return out if self.starting else transpose(out, sup)


class Transition(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.norm = nn.LayerNorm(cfg.C)
        self.l1 = nn.Linear(cfg.C, 4 * cfg.C)
        self.l2 = nn.Linear(4 * cfg.C, cfg.C)

    def _f(self, h):
        return h + self.l2(nn.relu(self.l1(self.norm(h))))

    def __call__(self, h, sup, lean=False):
        return pointwise(self._f, h, lean=lean)


class Condensation(nn.Module):
    """Dynamic pair condensation from the learned contact head <a_i, b_j> with threshold mu."""

    def __init__(self, cfg):
        super().__init__()
        self.cfg = cfg
        self.norm = nn.LayerNorm(cfg.C)
        self.pool = nn.Linear(cfg.C, 2)
        self.wa = mx.eye(cfg.c_m, cfg.c_code) + 0.05 * mx.random.normal((cfg.c_m, cfg.c_code))
        self.wb = mx.eye(cfg.c_m, cfg.c_code) + 0.05 * mx.random.normal((cfg.c_m, cfg.c_code))
        self.log_kappa = mx.array(2.5)
        self.mu = mx.array(0.3)
        self.embed = nn.Linear(cfg.c_m ** 2 + 2, cfg.C)
        self.enorm = nn.LayerNorm(cfg.C)

    def codes(self, h, inp, sup):
        """Unit cell codes (G, r_s c_code) for a and b: denoised modes pooled over the active edges."""
        N, p = sup.N, sup.p
        F = inp["F"]                                                                 # (N, r_s, c_m)
        w = mx.where(sup.valid[..., None], self.pool(self.norm(h[:, 2 * p:])), -1e9)
        w = mx.softmax(mx.concatenate([mx.zeros((N, 1, 2)), w], axis=1), axis=1)     # self + K edges
        ids = mx.concatenate([mx.arange(N, dtype=mx.int32)[:, None], sup.nbr], axis=1)
        step = N if N <= 4096 else 2048
        out = []
        for a in range(0, N, step):
            f = mx.einsum("nkt,nksc->tnsc", w[a:a + step], F[ids[a:a + step]])
            out.append(mx.stack([f[0] @ self.wa, f[1] @ self.wb]).reshape(2, f.shape[1], -1))
            if step < N:
                mx.eval(out[-1])
        z = mx.concatenate(out, axis=1)
        G = -(-N // CELL)
        pad = mx.zeros((2, G * CELL - N, z.shape[-1]))
        z = mx.concatenate([z, pad], axis=1).reshape(2, G, CELL, -1).sum(2)
        return z * mx.rsqrt((z * z).sum(-1, keepdims=True) + 1e-8)

    def candidates(self, z, inp, N):
        """(G, probes * 2 scan) candidate cells from sorted projections, with a mask."""
        cfg = self.cfg
        G = z.shape[1]
        s = mx.stop_gradient(z[0] + z[1]) @ inp["probe"]                             # (G, probes)
        order = mx.argsort(s, axis=0).astype(mx.int32)
        g = mx.arange(G, dtype=mx.int32)
        rank = mx.put_along_axis(mx.zeros_like(order), order, mx.broadcast_to(g[:, None], order.shape), axis=0)
        off = mx.arange(-cfg.scan, cfg.scan + 1, dtype=mx.int32)
        pos = rank[:, :, None] + off
        ok = (pos >= 0) & (pos < G)
        pos = mx.clip(pos, 0, G - 1)
        cand = mx.stack([order[:, t][pos[:, t]] for t in range(cfg.probes)], axis=1).reshape(G, -1)
        ok = ok.reshape(G, -1)
        cand = mx.sort(mx.where(ok, cand, G), axis=-1)
        dup = mx.concatenate([mx.zeros((G, 1), dtype=mx.bool_), cand[:, 1:] == cand[:, :-1]], axis=1)
        ok = (cand < G) & ~dup
        cand = mx.where(ok, cand, 0)
        ci, cj = mx.minimum(g * CELL + CELL // 2, N - 1), mx.minimum(cand * CELL + CELL // 2, N - 1)
        near = mx.abs(ci[:, None] - cj) <= HALF_WIN + CELL
        pi, pj = inp["partner"][ci][:, None], inp["partner"][cj]
        chord = ((pi >= 0) & (mx.abs(pi - cj) <= HALF_WIN + CELL)) | ((pj >= 0) & (mx.abs(pj - ci[:, None]) <= HALF_WIN + CELL))
        return cand, ok & ~near & ~chord, ci, cj

    def __call__(self, h, inp, sup, lean=False):
        cfg, N, p = self.cfg, sup.N, sup.p
        z = self.codes(h, inp, sup)
        cand, ok, ci, cj = self.candidates(z, inp, N)
        G = cand.shape[0]
        step = G if not lean else 1024
        sc = []
        for a in range(0, G, step):
            c = cand[a:a + step]
            za, zb = z[0][a:a + step, :, None], z[1][a:a + step, :, None]
            sc.append(0.5 * (z[1][c] @ za + z[0][c] @ zb)[..., 0])
            if lean:
                mx.eval(sc[-1])
        score = mx.concatenate(sc)
        logit = mx.exp(self.log_kappa) * (score - self.mu)
        rankd = mx.stop_gradient(mx.where(ok & (logit > 0), logit, -mx.inf))
        top = mx.argsort(-rankd, axis=-1)[:, :K_DYN].astype(mx.int32)
        keep = mx.isfinite(mx.take_along_axis(rankd, top, axis=-1))
        cells = mx.take_along_axis(cand, top, axis=-1)
        lg = mx.take_along_axis(logit, top, axis=-1)
        v = mx.arange(N, dtype=mx.int32)
        cell, r = v // CELL, v % CELL
        j = cells[cell] * CELL + r[:, None]
        valid = keep[cell] & (j < N)
        lg = lg[cell]
        nbr = mx.concatenate([mx.where(valid, j, 0), sup.nbr[:, K_DYN:]], axis=1)
        new = build_support(sup.piv, nbr, mx.concatenate([valid, sup.valid[:, K_DYN:]], axis=1), cfg.Kt)
        # value on a new edge: background of the current state plus a gated embedding of the exact coupling
        if lean:
            bg = []
            for c0 in range(0, cfg.C, 8):
                U, V, _ = factors(h[..., c0:c0 + 8], sup, cfg.eps_rel)
                bg.append((U[:, :, None, :] @ V[:, new.nbr[:, :K_DYN]].swapaxes(-1, -2))[:, :, 0].transpose(1, 2, 0))
                mx.eval(bg[-1])
            bg = mx.concatenate(bg, axis=-1)
        else:
            U, V, _ = factors(h, sup, cfg.eps_rel)
            bg = (U[:, :, None, :] @ V[:, new.nbr[:, :K_DYN]].swapaxes(-1, -2))[:, :, 0].transpose(1, 2, 0)
        F = inp["F"]
        J = coupling(F, F[new.nbr[:, :K_DYN]])
        gate = mx.sigmoid(lg)[..., None]
        feat = mx.concatenate([J, gate, mx.tanh(0.25 * lg)[..., None]], axis=-1)
        E = (self.enorm(bg) + gate * self.embed(feat)) * new.valid[:, :K_DYN, None]
        h = mx.concatenate([h[:, :2 * p], E, h[:, 2 * p + K_DYN:] * new.valid[:, K_DYN:, None]], axis=1)
        return h, new, dict(logit=logit, ok=ok, ci=ci, cj=cj)


def coupling(Fi, Fj):
    """J_ij = sum_s F_si F_sj^T, flattened: Fi (N, s, c), Fj (N, m, s, c) -> (N, m, c^2)."""
    n, m, s, c = Fj.shape
    out = Fi.transpose(0, 2, 1)[:, None] @ Fj                                       # (N, m, c, c)
    return out.reshape(n, m, c * c)


def phases(t):
    """Smooth functions of the offset t = j - i with exact low rank (2 per period)."""
    per = mx.array([32.0, 64.0, 128.0, 256.0, 512.0, 1024.0])
    a = 2.0 * 3.141592653589793 * t[..., None].astype(mx.float32) / per
    return mx.concatenate([mx.cos(a), mx.sin(a)], axis=-1)


class KBCNet(nn.Module):
    def __init__(self, cfg: KBCConfig):
        super().__init__()
        self.cfg = cfg
        c = cfg.C
        n = cfg.n_in + cfg.c_m ** 2
        self.left = nn.Linear(n, c)
        self.right = nn.Linear(n, c)
        self.opm = nn.Linear(cfg.c_m ** 2, c)
        self.phase = nn.Linear(N_PHASE, c, bias=False)
        if cfg.use_sparse:
            self.rel = nn.Embedding(2 * HALF_WIN + 1, c)
            self.chord = nn.Embedding(K_CHORD, c)
        att = (lambda: [PivotAttention(cfg, True), PivotAttention(cfg, False)]) if cfg.use_triatt else (lambda: [])
        self.blocks = [[SLRTriangle(cfg, True), SLRTriangle(cfg, False), *att(), Transition(cfg)]
                       for _ in range(cfg.L)]
        if cfg.use_condense:
            self.condense = Condensation(cfg)
        self.head_norm = nn.LayerNorm(c)
        self.head = nn.Linear(c, 1)
        self.head.bias = mx.array([2.0794415])                                       # log 8, as in the dense head
        if cfg.use_smacof:
            self.conf = nn.Linear(c, 1)
        if not cfg.use_krein:
            self.lin = nn.Linear(cfg.p * c, 3)

    # ---------------------------------------------------------------- block 0
    def embed(self, inp):
        cfg, sup = self.cfg, Support(*inp["sup"])
        N, p = sup.N, sup.p
        f = mx.concatenate([inp["feats"], inp["Jii"]], axis=-1)
        lf, rf = self.left(f), self.right(f)
        i = mx.arange(N, dtype=mx.int32)
        t = sup.piv[None] - i[:, None]
        cols = lf[:, None] + rf[sup.piv][None] + self.opm(inp["J_cols"]) + self.phase(phases(t))
        rows = lf[sup.piv][None] + rf[:, None] + self.opm(inp["J_rows"]) + self.phase(phases(-t))
        te = sup.nbr - i[:, None]
        E = lf[:, None] + rf[sup.nbr] + self.opm(inp["J_edge"]) + self.phase(phases(te))
        if cfg.use_sparse:
            w0 = K_DYN + K_CHORD
            win = self.rel(mx.clip(te[:, w0:], -HALF_WIN, HALF_WIN) + HALF_WIN)
            ch = mx.broadcast_to(self.chord(mx.arange(K_CHORD))[None], (N, K_CHORD, cfg.C))
            E = E + mx.concatenate([mx.zeros((N, K_DYN, cfg.C)), ch, win], axis=1)
        return mx.concatenate([cols, rows, E * sup.valid[..., None]], axis=1), sup

    def _block(self, blk, h, sup, lean, ckpt):
        if lean or not ckpt:
            for m in blk:
                h = m(h, sup, lean)
            return h

        def fn(params, x):
            for m, q in zip(blk, params):
                m.update(q)
            for m in blk:
                x = m(x, sup, False)
            return x
        return mx.checkpoint(fn)([m.trainable_parameters() for m in blk], h)

    # ---------------------------------------------------------------- output
    def _head(self, zs):
        z = self.head_norm(zs)
        d = mx.exp(mx.clip(self.head(z)[..., 0], -4.0, 8.0))
        return d, (nn.softplus(self.conf(z)[..., 0] + 1.0) if self.cfg.use_smacof else mx.ones(d.shape))

    def geometry(self, h, sup, probe, lean=False, record=None):
        cfg, p, N = self.cfg, sup.p, sup.N
        ht = transpose(h, sup)
        zs = mx.concatenate([h[:, :p] + ht[:, :p], h[:, 2 * p:] + ht[:, 2 * p:]], axis=1)
        d, w = pointwise(self._head, zs, lean=lean)
        off = (mx.arange(N, dtype=mx.int32)[:, None] != sup.piv[None]).astype(mx.float32)
        dP, dE = d[:, :p] * off, d[:, p:] * sup.valid
        wP = w[:, :p] * off / (dP * dP + 1.0)
        wE = w[:, p:] * sup.valid / (dE * dE + 1.0)
        if cfg.use_krein:
            C = dP * dP
            W = Kr.symmetric_pinv(0.5 * (C[sup.piv] + C[sup.piv].T), cfg.eps_krein)
            Sd = (dE * dE - ((C @ W)[:, None, :] @ C[sup.nbr].swapaxes(-1, -2))[:, 0]) * sup.valid
            X, _ = Kr.schoenberg(Kr.distance_operator(C, W, Sd, sup), C @ probe)
        else:
            X = self.lin(self.head_norm(zs[:, :p]).reshape(N, -1))
        if record is not None:
            record.append(X)
        if cfg.use_smacof:
            X = Kr.optimal_scale(X, sup, dE, wE, dP, wP)
            if record is not None:
                record.append(X)
            near = None
            for t in range(cfg.T_sm):
                if t == cfg.T_sm // 2:
                    near = Kr.near_pairs(X, cfg.r_rep, 1.0)
                X = Kr.guttman_step(X, sup, dE, wE, dP, wP, near)
                if record is not None:
                    record.append(X)
        X = Kr.separate(X, cfg.r_rep)
        if record is not None:
            record.append(X)
        return dict(X=X - X.mean(0, keepdims=True), dE=dE, dP=dP)

    def __call__(self, inp, record=None, lean=None):
        cfg = self.cfg
        h, sup = self.embed(inp)
        lean = h.shape[0] > 2048 if lean is None else lean
        ckpt = self.training and h.shape[0] >= cfg.ckpt_min_N
        aux = None
        for l, blk in enumerate(self.blocks):
            h = self._block(blk, h, sup, lean, ckpt and l % 2 == 1)
            if l == 0 and cfg.use_condense:
                h, sup, aux = self.condense(h, inp, sup, lean)
                if lean:
                    mx.eval(h, *sup.arrays())
        out = self.geometry(h, sup, inp["start"], lean, record)
        out.update(sup=sup, cond=aux)
        return out


def n_params(model) -> int:
    return int(sum(v.size for _, v in tree_flatten(model.parameters())))
