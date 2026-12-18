"""Pillar 2: Bose-Einstein graph filtering, Woodbury dual precision and GPU contact extraction.

Graph. G = chain + chords, A its adjacency (O(N) non-zeros), L = I - D^{-1/2} A D^{-1/2} the
normalised Laplacian, spectrum in [0, 2].

Step A (Bose-Einstein filter, before any product of M with itself). For each beta in {0.5, 2, 6}
    P_beta = (1/3) sum_{k=1}^{3} exp(-k beta L),     M~_beta = M P_beta   (along the vertex axis).
exp(-t L) = e^{-t} [I_0(t) + 2 sum_{n>=1} (-1)^n I_n(t) T_n(L - I)] (Chebyshev-Bessel series); the series
is cut at the first degree n with e^{-t} I_n(t) < CHEB_TOL for the largest t. Every term is one sparse
product, O(N S c_m). By associativity M~^T M~ = P_beta^T (M^T M) P_beta; no N x N array is formed.

Step B (Woodbury dual precision). F in R^{K_s x N} (K_s = S c_m) holds the filtered ensemble, one row
per (sample, channel). With lambda = LAMBDA_REL tr(F F^T) / K_s,
    (F^T F + lambda I_N)^{-1} F^T = F^T (F F^T + lambda I_{K_s})^{-1},
and the vertex precision is (F^T F + lambda I_N)^{-1} = (I_N - F^T Omega F) / lambda with
Omega = (F F^T + lambda I_{K_s})^{-1}. With p_i = Omega^{1/2} f_i (column i of F_prec = Omega^{1/2} F)
the partial correlation of vertices i and j is
    rho_ij = <p_i, p_j> / sqrt((1 - |p_i|^2)(1 - |p_j|^2)) = <q_i, q_j>,   q_i = p_i / sqrt(1 - |p_i|^2).
Only the K_s x K_s matrix is inverted (Newton-Schulz, GPU): O(N K_s^2) time.

Step C (contact edges E_corr, GPU, O(N log N)). The unit vectors q_i / |q_i| are sorted along
P = 12 random projections; every vertex takes the w = 24 vertices nearest in each sorted order as
candidates, scores them exactly (rho, mean over the temperatures), drops |i - j| <= window and pairs
within `window` of a known chord on both ends, and keeps the top k = 6.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx
import numpy as np
from scipy.special import ive

from .linalg import ns_sqrt_pair

BETAS = (0.5, 2.0, 6.0)
BOSE_TERMS = 3
CHEB_TOL = 1e-7
LAMBDA_REL = 0.1
K_CORR = 6
N_PROJ = 12
W_PROJ = 24
WINDOW = 4


# --------------------------------------------------------------------------- graph
def graph_edges(N: int, chords: mx.array):
    """Symmetric edge list (src, dst) of chain + chords and the edge weights of D^{-1/2} A D^{-1/2}."""
    i = mx.arange(N - 1)
    src = [i, i + 1]
    dst = [i + 1, i]
    if chords.shape[0]:
        src += [chords[:, 0], chords[:, 1]]
        dst += [chords[:, 1], chords[:, 0]]
    src = mx.concatenate(src).astype(mx.int32)
    dst = mx.concatenate(dst).astype(mx.int32)
    deg = mx.zeros((N,)).at[dst].add(mx.ones(dst.shape))
    w = mx.rsqrt(mx.maximum(deg[src], 1.0) * mx.maximum(deg[dst], 1.0))
    return dict(src=src, dst=dst, w=w, N=N)


def apply_shifted(G, X):
    """(L - I) X = -D^{-1/2} A D^{-1/2} X for X (N, C)."""
    m = mx.take(X, G["src"], axis=0) * G["w"][:, None]
    return -mx.zeros(X.shape).at[G["dst"]].add(m)


def bose_coefficients(betas=BETAS, terms=BOSE_TERMS, tol=CHEB_TOL):
    """Chebyshev coefficients c[b, n] of P_beta = (1/terms) sum_k exp(-k beta L) in T_n(L - I)."""
    t_max = max(betas) * terms
    n_max = 1
    while ive(n_max, t_max) >= tol:
        n_max += 1
    n = np.arange(n_max + 1)
    C = np.zeros((len(betas), n_max + 1))
    for b, beta in enumerate(betas):
        for k in range(1, terms + 1):
            t = k * beta
            c = 2.0 * ((-1.0) ** n) * ive(n, t)
            c[0] /= 2.0
            C[b] += c / terms
    return C.astype(np.float32)


BOSE_C = bose_coefficients()


def bose_filter(G, X, coeffs=BOSE_C):
    """P_beta X for every beta: X (N, C) -> (B, N, C). Chebyshev three-term recurrence."""
    T0 = X
    T1 = apply_shifted(G, X)
    out = [c[0] * T0 + c[1] * T1 for c in coeffs.tolist()]
    for n in range(2, coeffs.shape[1]):
        T0, T1 = T1, 2.0 * apply_shifted(G, T1) - T0
        out = [o + c[n] * T1 for o, c in zip(out, coeffs.tolist())]
    return mx.stack(out)


def smooth_ensemble(G, M: mx.array, use_bose: bool = True):
    """M (S, N, c) -> filtered ensembles (T, S, N, c); T = 1 (unfiltered) when use_bose is False."""
    S, N, c = M.shape
    if not use_bose:
        return M[None]
    X = M.transpose(1, 0, 2).reshape(N, S * c)
    Y = bose_filter(G, X)
    return Y.reshape(len(BETAS), N, S, c).transpose(0, 2, 1, 3)


# --------------------------------------------------------------------------- Woodbury
def flatten_features(Ms: mx.array):
    """(T, S, N, c) -> F (T, K_s, N), K_s = S c, rows scaled by 1 / sqrt(K_s)."""
    T, S, N, c = Ms.shape
    return Ms.transpose(0, 1, 3, 2).reshape(T, S * c, N) / np.sqrt(S * c)


def woodbury_dual(F: mx.array, lam_rel: float = LAMBDA_REL, iters: int = 40):
    """Omega = (F F^T + lambda I)^{-1} and Omega^{1/2} for F (T, K, N); lambda = lam_rel tr(F F^T) / K."""
    K = F.shape[-2]
    A = F @ F.swapaxes(-1, -2)
    lam = lam_rel * mx.trace(A, axis1=-2, axis2=-1)[..., None, None] / K
    A = A + lam * mx.eye(K)
    Ah, Aih = ns_sqrt_pair(A, iters)
    return Aih @ Aih, Aih, lam


def precision_features(F: mx.array, lam_rel: float = LAMBDA_REL):
    """q (T, K, N) with <q_i, q_j> = partial correlation rho_ij; also |p_i|^2."""
    _, Aih, _ = woodbury_dual(F, lam_rel)
    P = Aih @ F
    n2 = (P * P).sum(-2, keepdims=True)
    q = P * mx.rsqrt(mx.maximum(1.0 - n2, 1e-6))
    return q, n2


def unit_columns(F: mx.array):
    return F * mx.rsqrt((F * F).sum(-2, keepdims=True) + 1e-12)


# --------------------------------------------------------------------------- contact edges
def partner_table(N: int, chords: mx.array, width: int = 2):
    """(N, width) chord partners, -1 where none (vertices of this generator carry at most one chord)."""
    P = mx.full((N, width), -1, dtype=mx.int32)
    if chords.shape[0] == 0:
        return P
    a, b = chords[:, 0].astype(mx.int32), chords[:, 1].astype(mx.int32)
    P0 = mx.full((N,), -1, dtype=mx.int32).at[a].maximum(b).at[b].maximum(a)
    P1 = mx.full((N,), N + 1, dtype=mx.int32).at[a].minimum(b).at[b].minimum(a)
    P1 = mx.where((P1 <= N) & (P1 != P0), P1, -1)
    return mx.stack([P0, P1], axis=1)[:, :width]


def chord_near(i: mx.array, j: mx.array, partner: mx.array, window: int):
    """True where some i' with |i' - i| <= window has a chord partner p with |p - j| <= window."""
    N = partner.shape[0]
    hit = mx.zeros(i.shape, dtype=mx.bool_)
    for o in range(-window, window + 1):
        ii = mx.clip(i + o, 0, N - 1)
        ok_i = (i + o >= 0) & (i + o < N)
        for c in range(partner.shape[1]):
            p = partner[ii, c]
            hit = hit | (ok_i & (p >= 0) & (mx.abs(p - j) <= window))
    return hit


def sorted_window_candidates(U: mx.array, n_proj: int, w: int, seed: int):
    """Candidates (N, n_proj * w) from w neighbours in the sorted order of n_proj random projections."""
    N, d = U.shape
    key = mx.random.key(seed)
    Rp = mx.random.normal((d, n_proj), key=key)
    z = (U @ Rp).T                                            # (P, N)
    order = mx.argsort(z, axis=-1).astype(mx.int32)             # (P, N)
    rank = mx.zeros((n_proj, N), dtype=mx.int32)
    rank = mx.put_along_axis(rank, order, mx.broadcast_to(mx.arange(N, dtype=mx.int32), (n_proj, N)), axis=-1)
    half = w // 2
    offs = mx.concatenate([mx.arange(-half, 0), mx.arange(1, w - half + 1)]).astype(mx.int32)
    pos = mx.clip(rank[:, :, None] + offs[None, None], 0, N - 1)           # (P, N, w)
    cand = mx.take_along_axis(order[:, None, :], pos.reshape(n_proj, 1, -1), axis=-1).reshape(n_proj, N, w)
    return cand.transpose(1, 0, 2).reshape(N, n_proj * w)


def dedupe(cand: mx.array):
    """Sort candidate rows and flag repeated entries."""
    c = mx.sort(cand, axis=-1)
    dup = mx.concatenate([mx.zeros((c.shape[0], 1), dtype=mx.bool_), c[:, 1:] == c[:, :-1]], axis=-1)
    return c, dup


def contact_edges(Q: mx.array, Rw: mx.array, partner: mx.array, k: int = K_CORR, n_proj: int = N_PROJ,
                  w: int = W_PROJ, window: int = WINDOW, chunk_bytes: float = 2 ** 28, seed: int = 7):
    """Top-k partners by <Q_i, Q_j> (Q (N, d), mean partial correlation) with the raw scores <Rw_i, Rw_j>.

    Returns idx (N, k) int32, rho (N, k), raw (N, k), valid (N, k) bool.
    """
    N, d = Q.shape
    Un = Q * mx.rsqrt((Q * Q).sum(-1, keepdims=True) + 1e-12)
    cand, dup = dedupe(sorted_window_candidates(Un, n_proj, w, seed))
    i = mx.broadcast_to(mx.arange(N, dtype=mx.int32)[:, None], cand.shape)
    bad = dup | (mx.abs(cand - i) <= window) | chord_near(i, cand, partner, window)
    C = cand.shape[1]
    step = max(1, int(chunk_bytes // (C * d * 4)))
    scores = []
    for a in range(0, N, step):
        b = min(N, a + step)
        Qc = mx.take(Q, cand[a:b].reshape(-1), axis=0).reshape(b - a, C, d)
        s = (Qc * Q[a:b, None, :]).sum(-1)
        mx.eval(s)
        scores.append(s)
    S = mx.concatenate(scores, axis=0)
    S = mx.where(bad, -mx.inf, S)
    top = mx.argpartition(-S, k - 1, axis=-1)[:, :k]
    idx = mx.take_along_axis(cand, top, axis=-1)
    rho = mx.take_along_axis(S, top, axis=-1)
    valid = mx.isfinite(rho)
    rho = mx.where(valid, rho, 0.0)
    raw = (mx.take(Rw, idx.reshape(-1), axis=0).reshape(N, k, -1) * Rw[:, None, :]).sum(-1)
    raw = mx.where(valid, raw, 0.0)
    return idx, rho, raw, valid


def coupling_inputs(M: mx.array, chords: mx.array, use_bose: bool = True, use_woodbury: bool = True,
                    lam_rel: float = LAMBDA_REL):
    """Full Pillar-2 preprocessing. Returns dict with F_raw, F_prec (T, K_s, N), contact edges and graph."""
    S, N, c = M.shape
    G = graph_edges(N, chords)
    Ms = smooth_ensemble(G, M, use_bose)
    F = flatten_features(Ms)
    T = F.shape[0]
    Fr = unit_columns(F)                                          # raw (cosine) correlation features
    if use_woodbury:
        q, _ = precision_features(F, lam_rel)
        Fp = q
    else:
        Fp = Fr
    Qcat = Fp.transpose(2, 0, 1).reshape(N, -1) / np.sqrt(T)
    Rcat = Fr.transpose(2, 0, 1).reshape(N, -1) / np.sqrt(T)
    partner = partner_table(N, chords)
    idx, rho, raw, valid = contact_edges(Qcat, Rcat, partner)
    return dict(F_raw=F, F_prec=Fp, idx=idx, rho=rho, raw=raw, valid=valid, partner=partner, graph=G)
