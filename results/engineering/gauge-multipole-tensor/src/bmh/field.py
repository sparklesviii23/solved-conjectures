"""Pillar 3: Bochner-Glauber random-feature field with an analytic force (GPU, O(N R D)).

Kernel. G(r) = (r^2 + eps^2)^{-1/2}, eps = 1, is fitted on r in [0, R_FIT] by a sum of M_t = 5 positive
Gaussians, G(r) ~ sum_m w_m exp(-t_m r^2) (least squares on the relative error, then an L^p refinement
towards the minimax fit). The fit is computed once at import; its maximum relative error is FIT_ERROR.

Bochner. exp(-t |x - y|^2) = E_omega[cos(sqrt(2 t) omega . (x - y))], omega ~ N(0, I_D). With orthogonal
random features (ORF: orthogonal blocks, rows rescaled by chi_D norms) Omega (R x D), R = N_FEAT, and
    psi_t(x) = R^{-1/2} [cos(sqrt(2t) Omega x), sin(sqrt(2t) Omega x)] in R^{2R},
psi_t(x) . psi_t(y) = R^{-1} sum_r cos(sqrt(2t) omega_r . (x - y)) (exactly translation invariant). The field of
charges q (N, H) in the native fiber dimension D,
    Phi(x_i) = sum_m w_m psi_{t_m}(x_i)^T S_m,   S_m = sum_j psi_{t_m}(x_j) q_j,
and its exact gradient (chain rule of cos and sin) cost O(N M_t R (D + H)).

Frame. In R^3 the field is evaluated in the principal frame of the fiber (closed-form 3 x 3 symmetric
eigen-decomposition; axis signs from third moments; right-handed), so the R^3 stage is exactly
SE(3)-equivariant. In R^D, D > 3, the random features fix an orientation: the field there is
rotation-equivariant in distribution only.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import math

import mlx.core as mx
import numpy as np
from scipy.optimize import least_squares

M_T = 5
R_FIT = 40.0
EPS = 1.0
N_FEAT = 32


# --------------------------------------------------------------------------- Gaussian-sum fit
def _fit_grid():
    return np.concatenate([np.linspace(0.0, 2.0, 200), np.geomspace(2.0, R_FIT, 1200)[1:]])


def _gsum(p, r):
    M = len(p) // 2
    return (np.exp(p[:M])[None] * np.exp(-np.exp(p[M:])[None] * r[:, None] ** 2)).sum(1)


def fit_gaussians(M: int = M_T, eps: float = EPS):
    r = _fit_grid()
    G = 1.0 / np.sqrt(r ** 2 + eps ** 2)
    best = None
    for trial in range(12):
        rng = np.random.default_rng(trial)
        t0 = np.sort(np.geomspace(2e-4, 1.5, M) * np.exp(rng.normal(0.0, 0.4, M)))
        p = np.concatenate([np.log(np.full(M, 0.3)), np.log(t0)])
        for pw in (1, 2, 4, 8):
            res = least_squares(lambda q: np.abs(_gsum(q, r) / G - 1.0) ** pw * np.sign(_gsum(q, r) / G - 1.0)
                                if pw > 1 else _gsum(q, r) / G - 1.0, p, max_nfev=4000)
            p = res.x
        err = float(np.abs(_gsum(p, r) / G - 1.0).max())
        if best is None or err < best[0]:
            best = (err, p)
    err, p = best
    w, t = np.exp(p[:M]), np.exp(p[M:])
    o = np.argsort(t)
    return w[o], t[o], err


W_FIT, T_FIT, FIT_ERROR = fit_gaussians()


W_MX = mx.array(W_FIT.astype(np.float32))
T_MX = mx.array(T_FIT.astype(np.float32))


def gsum_kernel(r: np.ndarray) -> np.ndarray:
    return (W_FIT[None] * np.exp(-T_FIT[None] * np.asarray(r)[..., None] ** 2)).sum(-1)


# --------------------------------------------------------------------------- orthogonal random features
def orf_matrix(D: int, R: int = N_FEAT, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng([31, D, seed])
    blocks = []
    while sum(b.shape[0] for b in blocks) < R:
        Q, _ = np.linalg.qr(rng.normal(size=(D, D)))
        norms = np.sqrt(rng.chisquare(D, size=D))
        blocks.append(Q * norms[:, None])
    return np.concatenate(blocks, 0)[:R].astype(np.float32)


_ORF = {}


def orf(D: int) -> mx.array:
    """(M_T, R, D): sqrt(2 t_m) Omega_m for the fiber dimension D (one ORF matrix per scale)."""
    if D not in _ORF:
        _ORF[D] = mx.array(np.stack([math.sqrt(2.0 * t) * orf_matrix(D, seed=m) for m, t in enumerate(T_FIT)]))
    return _ORF[D]


def field_and_grad(Y: mx.array, q: mx.array):
    """Phi (B, N, H) and grad_x Phi (B, N, H, D) for coordinates Y (B, N, D), charges q (B, N, H)."""
    B, N, D = Y.shape
    Om = orf(D)                                                     # (M, R, D)
    R = Om.shape[1]
    w = W_MX
    th = mx.einsum("bnd,mrd->bmnr", Y, Om)                           # (B, M, N, R)
    C, Sn = mx.cos(th), mx.sin(th)
    Sc = mx.einsum("bmnr,bnh->bmrh", C, q) / R                      # (B, M, R, H)
    Ss = mx.einsum("bmnr,bnh->bmrh", Sn, q) / R
    wm = w[None, :, None, None]
    phi = (wm * (C @ Sc + Sn @ Ss)).sum(1)                           # (B, N, H)
    # grad_x [cos(th) . Sc + sin(th) . Ss] = sum_r (-sin(th_r) Sc_rh + cos(th_r) Ss_rh) Omega_r
    H = q.shape[-1]
    Uc = (Sc[..., None] * Om[None, :, :, None, :]).reshape(B, M_T, R, H * D)
    Us = (Ss[..., None] * Om[None, :, :, None, :]).reshape(B, M_T, R, H * D)
    gr = (wm * ((-Sn) @ Uc + C @ Us)).sum(1).reshape(B, N, H, D)
    return phi, gr


def direct_field(Y: mx.array, q: mx.array, eps: float = EPS, chunk: int = 512):
    """Exact O(N^2) field sum_j G(|y_i - y_j|) q_j and gradient (reference only)."""
    B, N, D = Y.shape
    phis, grads = [], []
    for a in range(0, N, chunk):
        Yi = Y[:, a:a + chunk]
        dv = Yi[:, :, None, :] - Y[:, None, :, :]                  # (B, n, N, D)
        r2 = (dv * dv).sum(-1)
        G = mx.rsqrt(r2 + eps * eps)
        phis.append(G @ q)
        dG = -(G ** 3)[..., None] * dv                               # grad_x_i G
        grads.append(mx.einsum("bnjd,bjh->bnhd", dG, q))
        mx.eval(phis[-1], grads[-1])
    return mx.concatenate(phis, 1), mx.concatenate(grads, 1)


def direct_gsum_field(Y: mx.array, q: mx.array, chunk: int = 512):
    """Exact O(N^2) field of the fitted Gaussian sum (reference for the random-feature error)."""
    w, t = W_MX, T_MX
    B, N, D = Y.shape
    out = []
    for a in range(0, N, chunk):
        dv = Y[:, a:a + chunk, None, :] - Y[:, None, :, :]
        r2 = (dv * dv).sum(-1)
        G = (w * mx.exp(-t * r2[..., None])).sum(-1)
        out.append(G @ q)
        mx.eval(out[-1])
    return mx.concatenate(out, 1)


# --------------------------------------------------------------------------- closed-form principal frame in R^3
def _cross(a, b):
    return mx.stack([a[..., 1] * b[..., 2] - a[..., 2] * b[..., 1],
                     a[..., 2] * b[..., 0] - a[..., 0] * b[..., 2],
                     a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]], axis=-1)


def _unit(v):
    return v * mx.rsqrt((v * v).sum(-1, keepdims=True) + 1e-30)


def _eigvec(C, lam):
    """Unit eigenvector of symmetric C (B, 3, 3) for eigenvalue lam (B,): largest cross product of rows."""
    Ms = C - lam[:, None, None] * mx.eye(3)
    r0, r1, r2 = Ms[:, 0], Ms[:, 1], Ms[:, 2]
    cs = mx.stack([_cross(r0, r1), _cross(r0, r2), _cross(r1, r2)], axis=1)      # (B, 3, 3)
    n = (cs * cs).sum(-1)
    k = mx.argmax(n, axis=1)
    v = mx.take_along_axis(cs, k[:, None, None], axis=1)[:, 0]
    return _unit(v)


def principal_frame3(X: mx.array):
    """Centroid (B, 1, 3) and proper rotation A (B, 3, 3), columns = principal axes (descending variance)."""
    X = mx.stop_gradient(X)
    mu = X.mean(axis=1, keepdims=True)
    Y = X - mu
    C = Y.swapaxes(1, 2) @ Y / Y.shape[1]
    q = (C[:, 0, 0] + C[:, 1, 1] + C[:, 2, 2]) / 3.0
    p1 = C[:, 0, 1] ** 2 + C[:, 0, 2] ** 2 + C[:, 1, 2] ** 2
    p2 = (C[:, 0, 0] - q) ** 2 + (C[:, 1, 1] - q) ** 2 + (C[:, 2, 2] - q) ** 2 + 2.0 * p1
    p = mx.sqrt(p2 / 6.0 + 1e-30)
    Bm = (C - q[:, None, None] * mx.eye(3)) / p[:, None, None]
    detB = (Bm[:, 0, 0] * (Bm[:, 1, 1] * Bm[:, 2, 2] - Bm[:, 1, 2] * Bm[:, 2, 1])
            - Bm[:, 0, 1] * (Bm[:, 1, 0] * Bm[:, 2, 2] - Bm[:, 1, 2] * Bm[:, 2, 0])
            + Bm[:, 0, 2] * (Bm[:, 1, 0] * Bm[:, 2, 1] - Bm[:, 1, 1] * Bm[:, 2, 0]))
    phi = mx.arccos(mx.clip(detB / 2.0, -1.0, 1.0)) / 3.0
    l1 = q + 2.0 * p * mx.cos(phi)
    l3 = q + 2.0 * p * mx.cos(phi + 2.0 * math.pi / 3.0)
    v1 = _eigvec(C, l1)
    v3 = _eigvec(C, l3)
    v3 = _unit(v3 - (v3 * v1).sum(-1, keepdims=True) * v1)
    s1 = mx.where(((Y @ v1[..., None]) ** 3).sum(axis=(1, 2)) >= 0, 1.0, -1.0)
    s3 = mx.where(((Y @ v3[..., None]) ** 3).sum(axis=(1, 2)) >= 0, 1.0, -1.0)
    v1 = v1 * s1[:, None]
    v3 = v3 * s3[:, None]
    v2 = _cross(v3, v1)
    return mu, mx.stack([v1, v2, v3], axis=-1)
