"""BMH-Net: Bose-Minkowski holographic resolvent geometry. O(N) memory, O(N log N) time, GPU only.

Inputs (from bmh.data.prepare, computed once per structure on the GPU):
  node features (N, n_in); filtered ensemble F (T, K_s, N) and its Woodbury precision features
  F_prec (T, K_s, N) (Pillar 2); Nystrom geodesic Gram factors K_nm (N, m), W_geo (m, m) (Pillar 1); static edges with
  E_corr (Pillar 4).
State: node features h (N, d); K fibers X^(k) (N, D_l) with fiber features g^(k) (N, d_f); SE(3) frames
in the R^3 blocks.

Block 0 input (spectral warm start, Pillar 1): X0_k = rank-D_0 spectral coordinates of the Gram hypothesis
G_k = a_k^2 G_geo + Z diag(c_k^2) Z^T (Nystrom geodesic Gram plus learned projections Z of F and F_prec);
unit radius of gyration, times a learned size, plus a small learned per-fiber offset.
Block l (pre-LayerNorm residual):
  1. h <- h + W_o [F_prec^T (W_mix (F_prec V))]_beta, V = W_i LN(h)    associative coupling, O(N K_s r)
  2. h <- h + MLP(LN(h));  g^(k) <- g^(k) + W h
  3. GPU hash k-NN; strip message passing (chain, window, dilated, chord, E_corr, k-NN)   Pillar 3-4
  4. light-cone global mixing (scalar and vector)                                       Pillar 1
  5. random-feature field of learned charges in R^{D_l}; x <- x + sum_h a_h grad phi_h / rms   Pillar 3
  6. frame blocks: (R_i, x_i) <- (R_i, x_i) exp(w_i, u_i)                                Pillar 4
  7. hard-sphere displacement on the strip edges
  8. g <- g + MLP(LN(g));  h <- h + W'' mean_k g^(k)
Dimension drops D_l -> D_{l+1}: x <- (x - xbar) W_l, W_l on the Stiefel manifold (Householder product);
blocks 2-5 add the cooling penalty |X - X W W^T|^2 / |X|^2 with W the composite map to R^3.
No NumPy call and no host transfer occur inside __call__.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import mlx.core as mx
import mlx.nn as nn

from gmt.annealing import frame_update
from . import lsh
from .field import field_and_grad, principal_frame3
from .lightcone import LightConeMix
from .linalg import householder_stiefel
from .spectral import rms_rows, spectral_coords
from .strip import StripLayer, batch_edges, repulsion

SCHEDULE = (16, 16, 8, 8, 4, 4, 3, 3)
SCHEDULE_3D = (3, 3, 3, 3, 3, 3, 3, 3)
INIT_SIZE = 3.0 * math.sqrt(3.0)    # initial radius of gyration (the GMT-Net v1 start)


@dataclass
class BMHConfig:
    n_in: int = 20
    d: int = 120
    d_f: int = 32
    K: int = 8
    schedule: tuple = SCHEDULE
    frame_from: int = 6
    H: int = 4
    c_m: int = 4
    S: int = 64
    T: int = 3
    r_c: int = 16
    z_c: int = 16
    m_land: int = 32
    use_woodbury: bool = True
    use_bose: bool = True
    use_spectral: bool = True
    use_dilated: bool = True
    window: int = 4
    r_min: float = 1.0
    eta_rep: float = 0.5
    name: str = "BMH-Full"
    extra: dict = field(default_factory=dict)


VARIANTS = ("BMH-Full", "BMH-NoWoodbury", "BMH-NoBoseSmooth", "BMH-NoSpectralInit", "BMH-NoDilated", "BMH-3DOnly")


def variant(name: str, **kw) -> BMHConfig:
    base = dict(name=name)
    if name == "BMH-NoWoodbury":
        base["use_woodbury"] = False
    elif name == "BMH-NoBoseSmooth":
        base.update(use_bose=False, T=1)
    elif name == "BMH-NoSpectralInit":
        base["use_spectral"] = False
    elif name == "BMH-NoDilated":
        base["use_dilated"] = False
    elif name == "BMH-3DOnly":
        base["schedule"] = SCHEDULE_3D
    elif name != "BMH-Full":
        raise ValueError(name)
    base.update(kw)
    return BMHConfig(**base)


def slog(x):
    return mx.sign(x) * mx.log1p(mx.abs(x))


def frames_from_chain(X: mx.array) -> mx.array:
    """Rotations R_i (B, N, 3, 3) from the chain neighbours of x_i (columns e1, e2, e3)."""
    N = X.shape[1]
    ar = mx.arange(N, dtype=mx.int32)
    nxt = mx.where(ar == N - 1, N - 2, mx.minimum(ar + 1, N - 1))
    prv = mx.where(ar == 0, 2, mx.where(ar == N - 1, N - 3, ar - 1))
    a = mx.take(X, nxt, axis=1) - X
    b = mx.take(X, prv, axis=1) - X
    e1 = a * mx.rsqrt((a * a).sum(-1, keepdims=True) + 1e-8)
    u = b - (b * e1).sum(-1, keepdims=True) * e1
    e2 = u * mx.rsqrt((u * u).sum(-1, keepdims=True) + 1e-8)
    e3 = mx.stack([e1[..., 1] * e2[..., 2] - e1[..., 2] * e2[..., 1],
                   e1[..., 2] * e2[..., 0] - e1[..., 0] * e2[..., 2],
                   e1[..., 0] * e2[..., 1] - e1[..., 1] * e2[..., 0]], axis=-1)
    return mx.stack([e1, e2, e3], axis=-1)


class PrecisionCoupling(nn.Module):
    """h <- h + W_out [F^T (W_mix (F V))]_beta, F (T, K_s, N) with K_s = S c_m; never forms N x N."""

    def __init__(self, d: int, T: int, c_m: int, r: int):
        super().__init__()
        self.c_m, self.r = c_m, r
        self.norm = nn.LayerNorm(d)
        self.inp = nn.Linear(d, r, bias=False)
        self.mix = mx.broadcast_to(mx.eye(c_m), (T, c_m, c_m)) + 0.01 * mx.random.normal((T, c_m, c_m))
        self.out = nn.Linear(T * r, d)
        self.scale = mx.array(0.1)

    def __call__(self, h, F):
        T, Ks, N = F.shape
        v = self.inp(self.norm(h))                                   # (N, r)
        U = (F @ v).reshape(T, Ks // self.c_m, self.c_m, self.r)      # (T, S, c, r)
        U = mx.einsum("tscr,tdc->tsdr", U, self.mix).reshape(T, Ks, self.r)
        o = F.swapaxes(-1, -2) @ U                                    # (T, N, r)
        o = o.transpose(1, 0, 2).reshape(N, T * self.r)
        o = o * mx.rsqrt((o * o).mean(-1, keepdims=True) + 1e-6)
        return h + self.scale * self.out(o)


class BMHBlock(nn.Module):
    def __init__(self, cfg: BMHConfig, D: int, frame: bool, last: bool):
        super().__init__()
        self.cfg, self.D, self.frame, self.last = cfg, D, frame, last
        self.fiber_chunk = None
        d, F, H = cfg.d, cfg.d_f, cfg.H
        self.coupling = PrecisionCoupling(d, cfg.T, cfg.c_m, cfg.r_c)
        self.h_norm = nn.LayerNorm(d)
        self.h1 = nn.Linear(d, 2 * d)
        self.h2 = nn.Linear(2 * d, d)
        self.to_fiber = nn.Linear(d, F)
        self.strip = StripLayer(F, frame)
        self.lc = LightConeMix(F)
        self.q_norm = nn.LayerNorm(F)
        self.charge = nn.Linear(F, H)
        self.phi_in = nn.Linear(H, F)
        self.force = nn.Linear(F, H)
        self.force.weight = mx.zeros_like(self.force.weight)      # the field force starts switched off
        self.force.bias = mx.zeros_like(self.force.bias)
        if frame:
            self.frame_head = nn.Linear(F, 6)
            self.frame_head.weight = self.frame_head.weight * 0.1
            self.frame_head.bias = mx.zeros((6,))
            self.frame_scale = mx.array([0.5, 1.0])
        self.g_norm = nn.LayerNorm(F)
        self.g1 = nn.Linear(F, 2 * F)
        self.g2 = nn.Linear(2 * F, F)
        if not last:
            self.to_node = nn.Linear(F, d)

    def __call__(self, h, g, X, R, inp):
        K, N, D = X.shape
        h = self.coupling(h, inp["F_prec"])
        h = h + self.h2(nn.silu(self.h1(self.h_norm(h))))
        hf = self.to_fiber(h)[None]
        kc = self.fiber_chunk or K
        parts = []
        for k0 in range(0, K, kc):
            sl = slice(k0, min(K, k0 + kc))
            o = self._fiber(g[sl] + hf, X[sl], None if R is None else R[sl], inp["se"])
            if kc < K:
                mx.eval(*[a for a in o if a is not None])
            parts.append(o)
        g = mx.concatenate([p[0] for p in parts], axis=0)
        X = mx.concatenate([p[1] for p in parts], axis=0)
        R = mx.concatenate([p[2] for p in parts], axis=0) if self.frame else None
        e_rep = sum(p[3] for p in parts)
        if not self.last:
            h = h + self.to_node(g.mean(axis=0))
        return h, g, X, R, e_rep

    def _fiber(self, g, X, R, se):
        cfg = self.cfg
        B, N, D = X.shape
        F = g.shape[-1]
        # canonical coordinates: principal frame in R^3 (rotation invariant), centred otherwise
        if D == 3:
            mu, A = principal_frame3(X)
            Yc = mx.stop_gradient((X - mu) @ A)
        else:
            Yc = mx.stop_gradient(X - X.mean(axis=1, keepdims=True))
        nb, nbv = lsh.knn(Yc, window=cfg.window)
        E = batch_edges(se, B, N, nb, nbv)
        gf, Xf = g.reshape(B * N, F), X.reshape(B * N, D)
        dg, dX = self.strip(gf, Xf, E, None if R is None else R.reshape(B * N, 3, 3))
        g, X = (gf + dg).reshape(B, N, F), (Xf + dX).reshape(B, N, D)
        dg, dX = self.lc(g, X)
        g, X = g + dg, X + dX
        # random-feature field of learned charges, native dimension D
        q = self.charge(self.q_norm(g))                                  # (B, N, H)
        if D == 3:
            mu, A = principal_frame3(X)
            phi, gY = field_and_grad((X - mu) @ A, q)
            gX = mx.einsum("bnhc,bdc->bnhd", gY, A)
        else:
            phi, gX = field_and_grad(X - mx.stop_gradient(X.mean(axis=1, keepdims=True)), q)
        rms = mx.sqrt((gX * gX).mean(axis=(1, 2, 3), keepdims=True) + 1e-8)
        coef = mx.tanh(self.force(g)) * 0.5
        X = X + mx.einsum("bnh,bnhd->bnd", coef, mx.stop_gradient(gX / rms))
        g = g + self.phi_in(slog(phi))
        if self.frame:
            wu = mx.tanh(self.frame_head(g))
            R, X = frame_update(R, X, self.frame_scale[0] * wu[..., :3], self.frame_scale[1] * wu[..., 3:])
        Xf = X.reshape(B * N, D)
        step, e_rep = repulsion(Xf, E, cfg.r_min)
        X = (Xf + cfg.eta_rep * step).reshape(B, N, D)
        g = g + self.g2(nn.silu(self.g1(self.g_norm(g))))
        return g, X, R, e_rep


class BMHNet(nn.Module):
    def __init__(self, cfg: BMHConfig):
        super().__init__()
        self.cfg = cfg
        d, F, K, D0 = cfg.d, cfg.d_f, cfg.K, cfg.schedule[0]
        self.inp = nn.Linear(cfg.n_in, d)
        self.inp_norm = nn.LayerNorm(d)
        self.x_init = nn.Linear(d, K * D0)
        self.g_init = nn.Linear(d, F)
        self.fiber_emb = 0.5 * mx.random.normal((K, F))
        if cfg.use_spectral:
            KsT = cfg.T * cfg.S * cfg.c_m
            self.z_raw = nn.Linear(KsT, cfg.z_c, bias=False)
            self.z_prec = nn.Linear(KsT, cfg.z_c, bias=False)
            self.spec_scale_geo = 0.1 * mx.random.normal((K,))
            self.spec_scale_z = -1.0 + 0.1 * mx.random.normal((K, 2 * cfg.z_c))
            self.size = nn.Linear(d, 1)
            self.size.weight = self.size.weight * 0.01
            self.size.bias = mx.array([math.log(math.expm1(INIT_SIZE))])
            self.x_init.weight = self.x_init.weight * 0.1
        drops = {}
        for b in range(1, len(cfg.schedule)):
            if cfg.schedule[b] < cfg.schedule[b - 1]:
                Din, Dout = cfg.schedule[b - 1], cfg.schedule[b]
                drops[str(b)] = mx.eye(Din)[:Dout] + 0.01 * mx.random.normal((Dout, Din))
        self.funnel = drops
        L = len(cfg.schedule)
        self.blocks = [BMHBlock(cfg, D, b >= cfg.frame_from, b == L - 1) for b, D in enumerate(cfg.schedule)]
        self.e_norm = nn.LayerNorm(F)
        self.e1 = nn.Linear(F, F)
        self.e2 = nn.Linear(F, 1, bias=False)          # a shared bias cancels in softmax over fibers

    # ------------------------------------------------------------------ Stiefel funnel
    def stiefel(self, b: int) -> mx.array:
        return householder_stiefel(self.funnel[str(b)], self.cfg.schedule[b])

    def composite_to3(self, b: int):
        """Orthonormal map from R^{D_b} to R^3 through the remaining drops."""
        W = None
        for c in range(b + 1, len(self.cfg.schedule)):
            if str(c) in self.funnel:
                Wc = self.stiefel(c)
                W = Wc if W is None else W @ Wc
        return W

    def cooling(self, X: mx.array, b: int) -> mx.array:
        W = self.composite_to3(b)
        if W is None:
            return mx.array(0.0)
        Xc = X - X.mean(axis=1, keepdims=True)
        res = Xc - (Xc @ W) @ W.T
        return ((res * res).sum(axis=(1, 2)) / ((Xc * Xc).sum(axis=(1, 2)) + 1e-9)).mean()

    # ------------------------------------------------------------------ forward
    def init_state(self, inp):
        cfg = self.cfg
        feats = inp["feats"]
        N = feats.shape[0]
        h = self.inp_norm(self.inp(feats))
        D0 = cfg.schedule[0]
        Xlin = self.x_init(h).reshape(N, cfg.K, D0).transpose(1, 0, 2)
        if cfg.use_spectral:
            Fr = inp["F_raw"].transpose(2, 0, 1).reshape(N, -1)
            Fp = inp["F_prec"].transpose(2, 0, 1).reshape(N, -1)
            Z = mx.concatenate([rms_rows(self.z_raw(Fr)), rms_rows(self.z_prec(Fp))], axis=-1) / math.sqrt(2.0)
            X0 = spectral_coords(inp["K_nm"], inp["W_geo"], Z, nn.softplus(self.spec_scale_geo),
                                 nn.softplus(self.spec_scale_z), D0)
            X0 = X0 - X0.mean(axis=1, keepdims=True)
            X0 = X0 * mx.rsqrt((X0 * X0).sum(-1).mean(-1)[:, None, None] + 1e-8)
            size = nn.softplus(self.size(h.mean(axis=0)))[0]
            X = (X0 + Xlin) * size
        else:
            X = Xlin * (INIT_SIZE / math.sqrt(D0))
        g = self.g_init(h)[None] + self.fiber_emb[:, None, :]
        return h, g, X

    def run_blocks(self, h, g, X, inp, start=0, stop=None, R=None, record=None):
        cfg = self.cfg
        stop = len(self.blocks) if stop is None else stop
        cool, rep = mx.array(0.0), mx.array(0.0)
        for b in range(start, stop):
            if str(b) in self.funnel and X.shape[-1] > cfg.schedule[b]:
                X = (X - X.mean(axis=1, keepdims=True)) @ self.stiefel(b)
            frame = b >= cfg.frame_from
            if frame and R is None:
                R = frames_from_chain(X)
            h, g, X, R, e = self.blocks[b](h, g, X, R if frame else None, inp)
            rep = e
            if 2 <= b <= 5 and X.shape[-1] > 3:
                cool = cool + self.cooling(X, b)
            if record is not None:
                record.append(mx.stop_gradient(X))
        return h, g, X, R, cool, rep

    def set_fiber_chunk(self, kc):
        for blk in self.blocks:
            blk.fiber_chunk = kc

    def energies(self, g):
        z = self.e_norm(g).mean(axis=1)
        return self.e2(nn.silu(self.e1(z)))[:, 0]

    def __call__(self, inp, record=None):
        h, g, X = self.init_state(inp)
        if record is not None:
            record.append(mx.stop_gradient(X))
        h, g, X, R, cool, rep = self.run_blocks(h, g, X, inp, record=record)
        return dict(X=X, energy=self.energies(g), cool=cool, rep=rep)


def n_params(model: nn.Module) -> int:
    from mlx.utils import tree_flatten
    return int(sum(v.size for _, v in tree_flatten(model.parameters())))
