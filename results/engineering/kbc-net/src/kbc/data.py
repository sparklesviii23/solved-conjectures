"""Per-structure O(N) preprocessing for KBC-Net (GPU) and the training batch.

1. Sample decomposition: G = M M^T (S x S, S = 64) over all vertices and channels, its top r_s eigenvectors Q,
   F = Q^T M / sqrt(S). The coupling J_ij = F_i^T F_j is the covariance M_i^T M_j / S restricted to these modes.
2. Pivots: 16 stratified centres and, in each of 8 equal strata, the vertex of largest mode energy.
3. Neighbour table: 8 dynamic slots (empty), 8 chord slots partner(i) - 3 .. + 4, 16 window slots |i - j| <= 8;
   triangle incidence table. Coupling values on the support.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import time
from dataclasses import dataclass

import mlx.core as mx
import numpy as np

from benchmarks import data as D
from .kernels import sym_eig
from .model import HALF_WIN, K_CHORD, K_DYN, K_WIN, coupling
from .pairs import build_support

N_STRATA = 8
_RNG = np.random.default_rng(71)
_PROBE = mx.array(_RNG.normal(size=(4096, 16)).astype(np.float32))
_START = mx.array(_RNG.normal(size=(512, 12)).astype(np.float32))


@dataclass
class Batch:
    N: int
    inp: dict
    Dt: mx.array | None
    mask: mx.array | None
    ex: dict
    prep_ms: float


def sample_modes(M, r_s: int):
    """F (N, r_s, c) from M (S, N, c): top r_s left singular directions of the S x (N c) matrix."""
    S, N, c = M.shape
    A = M.reshape(S, N * c)
    _, V = sym_eig((A @ A.T) / (N * c), sweeps=6)
    return (V[:, :r_s].T @ A).reshape(r_s, N, c).transpose(1, 0, 2) / S ** 0.5


def pivots(F, p: int):
    N = F.shape[0]
    n_mid = p - N_STRATA
    mid = ((mx.arange(n_mid) * 2 + 1) * N // (2 * n_mid)).astype(mx.int32)
    energy = (F * F).sum(axis=(1, 2))
    energy = energy.at[mid].add(-1e9)
    stratum = (mx.arange(N) * N_STRATA) // N
    hit = stratum[None] == mx.arange(N_STRATA)[:, None]
    top = mx.argmax(mx.where(hit, energy[None], -mx.inf), axis=1).astype(mx.int32)
    return mx.sort(mx.concatenate([mid, top]))


def static_neighbours(N: int, chords, use_sparse: bool = True):
    """(nbr, valid, partner): dynamic slots empty, chord slots, window slots."""
    i = mx.arange(N, dtype=mx.int32)[:, None]
    partner = mx.full((N,), -1, dtype=mx.int32)
    if chords.shape[0]:
        partner[chords[:, 0]] = chords[:, 1]
        partner[chords[:, 1]] = chords[:, 0]
    cj = partner[:, None] + mx.arange(-3, K_CHORD - 3, dtype=mx.int32)
    cv = (partner[:, None] >= 0) & (cj >= 0) & (cj < N) & (mx.abs(cj - i) > HALF_WIN)
    off = mx.concatenate([mx.arange(-HALF_WIN, 0), mx.arange(1, K_WIN - HALF_WIN + 1)]).astype(mx.int32)
    wj = i + off
    wv = (wj >= 0) & (wj < N)
    nbr = mx.concatenate([mx.zeros((N, K_DYN), dtype=mx.int32), cj, wj], axis=1)
    valid = mx.concatenate([mx.zeros((N, K_DYN), dtype=mx.bool_), cv, wv], axis=1)
    if not use_sparse:
        valid = mx.zeros_like(valid)
    return mx.where(valid, nbr, 0), valid, partner


def preprocess(feats, M, chords, cfg) -> dict:
    N = feats.shape[0]
    Mm = mx.array(M)
    ch = mx.array(np.asarray(chords, np.int32).reshape(-1, 2))
    F = sample_modes(Mm, cfg.r_s)
    piv = pivots(F, cfg.p)
    nbr, valid, partner = static_neighbours(N, ch, cfg.use_sparse)
    sup = build_support(piv, nbr, valid, cfg.Kt)
    mx.eval(F, *sup.arrays())
    c = cfg.c_m
    FP = mx.broadcast_to(F[piv][None], (N, cfg.p, cfg.r_s, c))
    J_cols = coupling(F, FP)
    J_rows = J_cols.reshape(N, cfg.p, c, c).swapaxes(-1, -2).reshape(N, cfg.p, c * c)
    step, JE = 4096, []
    for a in range(0, N, step):
        JE.append(coupling(F[a:a + step], F[sup.nbr[a:a + step]]) * sup.valid[a:a + step][..., None])
        mx.eval(JE[-1])
    inp = dict(feats=mx.array(feats), F=F, Jii=coupling(F, F[:, None])[:, 0], J_cols=J_cols, J_rows=J_rows,
               J_edge=mx.concatenate(JE), sup=sup.arrays(), partner=partner,
               probe=_PROBE[:cfg.r_s * cfg.c_code, :cfg.probes], start=_START[:cfg.p])
    mx.eval([v for v in inp.values() if isinstance(v, mx.array)])
    return inp


def prepare(ex, cfg, targets: bool = True) -> Batch:
    t0 = time.perf_counter()
    inp = preprocess(ex["feats"], ex["M"], ex["chords"], cfg)
    dt = (time.perf_counter() - t0) * 1e3
    N = ex["N"]
    Dt = mask = None
    if targets:
        Dt = mx.array(D.dmat(ex["X"]).astype(np.float32))
        mask = mx.array(np.triu(np.ones((N, N), np.float32), 1))
    return Batch(N, inp, Dt, mask, ex, dt)
