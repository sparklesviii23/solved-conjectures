"""GMT-Net: implicit geometric operator with O(N) memory and O(N log N) time per block.

State: node features h (N, d); K fibers of coordinates X^(k) (N, D_l) and fiber features g^(k)
(N, d_f); SE(3) frames R^(k) (N, 3, 3) in the R^3 blocks. No N x N array is formed.

Block l (Pre-LayerNorm residual):
  1. h <- h + EnsembleCoupling(h; M)                         Component 2, O(S N c_m r)
  2. h <- h + MLP(LN(h));  g^(k) <- g^(k) + W h
  3. strip message passing on E_near + proximity edges       Component 4, O(N d_near)
  4. multipole field of learned charges on the fiber          Component 3, O(N log N)
       g <- g + W' slog(phi),  x <- x + sum_h a_h(g) grad phi_h / rms
  5. frame blocks: (R_i, x_i) <- (R_i, x_i) exp(w_i, u_i),
       |w_i|_inf <= 1/2, |u_i|_inf <= 1 (tanh bounds)            Component 1
  6. hard-sphere displacement on the strip edges
  7. g <- g + MLP(LN(g));  h <- h + W'' mean_k g^(k)
Dimension drops (16 -> 8 -> 4 -> 3) project every fiber onto its leading principal axes.

Output: K hypotheses X^(k) in R^{N x 3} and energies E_k; the prediction is argmin_k E_k.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import mlx.core as mx
import mlx.nn as nn
import numpy as np

from . import annealing as an
from .associative_coupling import EnsembleCoupling
from .near_strip import StripLayer, batch_edges, repulsion
from .octree_fmm import build_forest, fmm_field, morton_knn


@dataclass
class GMTConfig:
    n_in: int = 20
    d: int = 128
    d_f: int = 32
    K: int = 8
    schedule: tuple = an.SCHEDULE
    frame_from: int = 6
    c_m: int = 4
    r_c: int = 16
    H: int = 4
    use_ensemble: bool = True
    use_multipole: bool = True
    window: int = 4
    k_knn: int = 8
    knn_scan: int = 16
    theta: float = 0.5
    n_leaf: int = 32
    eps: float = 1.0
    r_min: float = 1.0
    eta_rep: float = 0.5
    name: str = "GMT-Full"
    extra: dict = field(default_factory=dict)


def variant(name: str, **kw) -> GMTConfig:
    base = dict(name=name)
    if name == "GMT-3DOnly":
        base["schedule"] = an.SCHEDULE_3D
    elif name == "GMT-NoEnsemble":
        base["use_ensemble"] = False
    elif name == "GMT-NoMultipole":
        base["use_multipole"] = False
    elif name == "GMT-SingleFiber":
        base["K"] = 1
    elif name != "GMT-Full":
        raise ValueError(name)
    base.update(kw)
    return GMTConfig(**base)


X_SCALE = 3.0   # fixed initial coordinate scale per axis of a 3D start; scaled by sqrt(3/D0) so every schedule starts at the same radius of gyration


def slog(x):
    return mx.sign(x) * mx.log1p(mx.abs(x))


class GMTBlock(nn.Module):
    def __init__(self, cfg: GMTConfig, D: int, frame: bool, last: bool = False):
        super().__init__()
        self.cfg, self.D, self.frame, self.last = cfg, D, frame, last
        self.fiber_chunk = None
        d, F, H = cfg.d, cfg.d_f, cfg.H
        if cfg.use_ensemble:
            self.coupling = EnsembleCoupling(d, cfg.c_m, cfg.r_c)
        self.h_norm = nn.LayerNorm(d)
        self.h1 = nn.Linear(d, 2 * d)
        self.h2 = nn.Linear(2 * d, d)
        self.to_fiber = nn.Linear(d, F)
        self.strip = StripLayer(F, frame)
        if cfg.use_multipole:
            self.q_norm = nn.LayerNorm(F)
            self.charge = nn.Linear(F, H)
            self.phi_in = nn.Linear(H, F)
            self.force = nn.Linear(F, H)
        if frame:
            self.frame_head = nn.Linear(F, 6)
            self.frame_head.weight = self.frame_head.weight * 0.1
            self.frame_head.bias = mx.zeros((6,))
        self.g_norm = nn.LayerNorm(F)
        self.g1 = nn.Linear(F, 2 * F)
        self.g2 = nn.Linear(2 * F, F)
        if not last:
            self.to_node = nn.Linear(F, d)

    def __call__(self, h, g, X, R, M, se, stats=None):
        cfg = self.cfg
        K, N, D = X.shape
        if cfg.use_ensemble and M is not None:
            h = self.coupling(h, M)
        h = h + self.h2(nn.silu(self.h1(self.h_norm(h))))
        hf = self.to_fiber(h)[None]
        kc = self.fiber_chunk or K
        parts = []
        for k0 in range(0, K, kc):
            sl = slice(k0, min(K, k0 + kc))
            o = self._fiber(g[sl] + hf, X[sl], None if R is None else R[sl], se, stats)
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

    def _fiber(self, g, X, R, se, stats):
        """Fiber path for a group of fibers g (k, N, F), X (k, N, D), R (k, N, 3, 3) or None."""
        cfg = self.cfg
        K, N, D = X.shape
        F = g.shape[-1]
        # geometry of this block (piecewise constant in X): principal frame, tree, proximity edges
        A, _ = an.pca_basis(X)
        Y3 = an.to_principal(X, A, 3)
        knn, forest = None, None
        if cfg.use_multipole:
            Ynp = np.array(mx.stop_gradient(Y3), dtype=np.float64)
            forest = build_forest(Ynp, cfg.n_leaf, cfg.theta)
            if cfg.k_knn > 0:
                Xnp = np.array(mx.stop_gradient(X), dtype=np.float64)
                knn = morton_knn(Xnp, Ynp, forest.order, cfg.k_knn, cfg.knn_scan, exclude=cfg.window)
        E = batch_edges(se, K, N, knn)

        gf = g.reshape(K * N, F)
        Xf = X.reshape(K * N, D)
        Rf = R.reshape(K * N, 3, 3) if self.frame else None
        dg, dX, _ = self.strip(gf, Xf, E, Rf)
        gf = gf + dg
        Xf = Xf + dX

        if cfg.use_multipole:
            q = self.charge(self.q_norm(gf)).reshape(K, N, cfg.H)
            phi, gY = fmm_field(Y3, q, forest, cfg.eps)
            gX = mx.einsum("knhc,kdc->knhd", gY, A[:, :, :3])           # back to R^D
            rms = mx.sqrt((gX * gX).mean(axis=(1, 2, 3), keepdims=True) + 1e-8)
            coef = mx.tanh(self.force(gf)).reshape(K, N, cfg.H) * 0.5
            Xf = Xf + mx.einsum("knh,knhd->knd", coef, gX / rms).reshape(K * N, D)
            gf = gf + self.phi_in(slog(phi).reshape(K * N, cfg.H))
            if stats is not None:
                stats["m2l_pairs"] = stats.get("m2l_pairs", 0) + sum(len(t) for t, _ in forest.far)
                stats["p2p_pairs"] = stats.get("p2p_pairs", 0) + len(forest.near[0])

        if self.frame:
            wu = mx.tanh(self.frame_head(gf).reshape(K, N, 6))
            Rn, Xn = an.frame_update(R, Xf.reshape(K, N, 3), 0.5 * wu[..., :3], wu[..., 3:])
            R, Xf = Rn, Xn.reshape(K * N, 3)

        step, e_rep = repulsion(Xf, E, cfg.r_min)
        Xf = Xf + cfg.eta_rep * step
        gf = gf + self.g2(nn.silu(self.g1(self.g_norm(gf))))
        if stats is not None:
            stats["edges"] = stats.get("edges", 0) + E["n_edges"]
        return gf.reshape(K, N, F), Xf.reshape(K, N, D), R, e_rep


class GMTNet(nn.Module):
    def __init__(self, cfg: GMTConfig):
        super().__init__()
        self.cfg = cfg
        d, F, K = cfg.d, cfg.d_f, cfg.K
        self.inp = nn.Linear(cfg.n_in, d)
        self.inp_norm = nn.LayerNorm(d)
        self.x_init = nn.Linear(d, K * cfg.schedule[0])
        self.g_init = nn.Linear(d, F)
        self.fiber_emb = 0.5 * mx.random.normal((K, F))
        L = len(cfg.schedule)
        self.blocks = [GMTBlock(cfg, D, b >= cfg.frame_from, b == L - 1) for b, D in enumerate(cfg.schedule)]
        self.e_norm = nn.LayerNorm(F)
        self.e1 = nn.Linear(F, F)
        self.e2 = nn.Linear(F, 1)

    def init_state(self, feats):
        cfg = self.cfg
        N = feats.shape[0]
        h = self.inp_norm(self.inp(feats))
        X = self.x_init(h).reshape(N, cfg.K, cfg.schedule[0]).transpose(1, 0, 2) * (X_SCALE * (3.0 / cfg.schedule[0]) ** 0.5)
        g = self.g_init(h)[None] + self.fiber_emb[:, None, :]
        return h, g, X

    def run_blocks(self, h, g, X, M, se, start=0, stop=None, R=None, record=None, stats=None):
        cfg = self.cfg
        stop = len(self.blocks) if stop is None else stop
        cool = mx.array(0.0)
        rep = mx.array(0.0)
        for b in range(start, stop):
            D = cfg.schedule[b]
            if D < X.shape[-1]:
                X = an.project(X, D)
            frame = b >= cfg.frame_from
            if frame and R is None:
                R = an.frames_from_chain(X)
            h, g, X, R, e = self.blocks[b](h, g, X, R if frame else None, M, se, stats)
            rep = e
            if 2 <= b <= 5 and X.shape[-1] > 3:
                cool = cool + an.cooling_penalty(X)
            if record is not None:
                record.append(mx.stop_gradient(X))
        return h, g, X, R, cool, rep

    def set_fiber_chunk(self, kc):
        """Inference only: process kc fibers at a time (evaluated between groups) to bound memory."""
        for blk in self.blocks:
            blk.fiber_chunk = kc

    def energies(self, g):
        z = self.e_norm(g).mean(axis=1)
        return self.e2(nn.silu(self.e1(z)))[:, 0]

    def __call__(self, feats, M, se, record=None, stats=None):
        h, g, X = self.init_state(feats)
        if record is not None:
            record.append(mx.stop_gradient(X))
        h, g, X, R, cool, rep = self.run_blocks(h, g, X, M, se, record=record, stats=stats)
        return dict(X=X, energy=self.energies(g), cool=cool, rep=rep)


def n_params(model: nn.Module) -> int:
    from mlx.utils import tree_flatten
    return int(sum(v.size for _, v in tree_flatten(model.parameters())))
