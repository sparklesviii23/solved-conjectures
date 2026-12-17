"""Theorem 4: fermion-boson split softmax for 3-index triangle attention (MLX / Metal).

Starting-node triangle attention, one head:
    O_ij = sum_k softmax_k(l_ijk) v_ik,   l_ijk = <q_ij, k_ik> / sqrt(d) + b_jk.
Dense evaluation costs O(N^3 d). Split the keys of each (i, j) into a fermionic set F_ij (evaluated
exactly) and the complementary sea. With kbar_i = mean_k k_ik, s_ij = <q_ij, kbar_i>/sqrt(d) and
m_b = max b,
    exp(l_ijk) = exp(s_ij + m_b) * W_jk * kappa_i(q_ij, k_ik - kbar_i),
    W_jk = exp(b_jk - m_b),   kappa(q, c) = exp(<q, c> / sqrt(d)).
Bosonic condensate: W ~= phi psi^T (rank r_b, i-independent, fitted once with the fermion entries
imputed) and kappa_i(q, c) ~= f_q(q)^T f_k(c) (D features). Then for every i
    S_i[a] = sum_k psi_ka f_k(c_ik) [v_ik, 1]^T              (D x (d_v + 1), O(N r_b D d_v))
    Sea_ij = sum_a phi_ja f_q(q_ij)^T S_i[a]  -  sum_{k in F_ij} phi_j . psi_k f_q^T f_k [v_ik, 1]
(the second sum removes the condensate's own estimate of the fermion keys, so no key is counted
twice), and with lambda_ijk = l_ijk - s_ij - m_b and mu_ij = max(0, max_F lambda),
    [num, den]_ij = sum_{k in F_ij} e^{lambda_ijk - mu_ij} [v_ik, 1] + e^{-mu_ij} Sea_ij,
    O_ij = num / den.
Cost: O(N^2 (|F| (d + D) + r_b D d_v)) when F_ij = F_j is i-independent (near band + top-K bias keys);
an (i, j)-dependent top-K (rank-4 proxy or exact oracle) adds an O(N^3) selection pass and is an
ablation only.

Exactness limit: F_j = all keys -> the sea complement is empty and is masked to zero, so O is the
dense softmax up to round-off. Ending-node attention is the starting form on transposed (i, j).

Feature maps for kappa:
  "taylor2": per-node PCA axes E_i (p axes), a = E_i^T q / d^{1/4}, c = E_i^T (k - kbar) / d^{1/4},
             exp(a . c) ~= 1 + a . c + (a . c)^2 / 2 (features [1, a, vec(a a^T)/sqrt 2]), D = 1 + p + p^2;
             the residual <q_perp, c_perp> is dropped.
  "favor":   positive orthogonal random features exp(w^T x - |x|^2/2)/sqrt(D) on the full d-space
             (unbiased for exp(<x, y>)).
Spread certificates (per (i, j), over all keys of node i):
  isotropic   2 ||q|| R_i / sqrt(d),                    R_i = max_k ||k_ik - kbar_i||
  anisotropic 2 (sum_{a<=3} |q . e_a| R_a + ||q_perp|| R_perp) / sqrt(d)   (3-axis zonotope)
"""
from __future__ import annotations

import math
import time
from dataclasses import dataclass

import mlx.core as mx
import numpy as np


# ----------------------------------------------------------------------------------- data adapters
class Explicit:
    """Rows provider for fully materialized q [N,N,d], k [N,N,d], v [N,N,dv] (mx) and bias [N,N] (np)."""

    def __init__(self, q, k, v, bias):
        self.q, self.k, self.v, self.bias = q, k, v, np.asarray(bias, np.float32)
        self.N, self.d, self.dv = q.shape[0], q.shape[-1], v.shape[-1]

    def rows(self, i0, i1):
        return self.q[i0:i1], self.k[i0:i1], self.v[i0:i1]

    def ending(self) -> "Explicit":
        """Ending-node data: O_ij = sum_k softmax(q_ij . k_kj + b_ik) v_kj -> starting form on transposes."""
        T = lambda x: mx.transpose(x, (1, 0, 2))  # noqa: E731
        return Explicit(T(self.q), T(self.k), T(self.v), self.bias)


def ending_reference(q, k, v, bias):
    """Direct ending-node formula (small N): logits[i, j, k] = q_ij . k_kj / sqrt d + b_ik."""
    d = q.shape[-1]
    lg = mx.einsum("ijd,kjd->ijk", q, k) / math.sqrt(d) + mx.array(bias)[:, None, :]
    p = mx.softmax(lg, axis=-1)
    return mx.einsum("ijk,kjd->ijd", p, v)


# ----------------------------------------------------------------------------------- dense reference
def dense_attention(src, chunk: int = 8, keep_every: int = 1):
    """Exact streamed softmax over row chunks (the O(N^3) reference). Returns (O [N,N,dv] np, seconds).
    keep_every > 1 keeps the output of every keep_every-th chunk only (memory bound at large N)."""
    N, d = src.N, src.d
    bias = mx.array(src.bias)
    outs, secs = [], 0.0
    for i0 in range(0, N, chunk):
        q, k, v = src.rows(i0, min(N, i0 + chunk))
        mx.eval(q, k, v)
        t0 = time.perf_counter()
        lg = (q @ mx.transpose(k, (0, 2, 1))) / math.sqrt(d) + bias[None]
        o = mx.softmax(lg, axis=-1) @ v
        mx.eval(o)
        secs += time.perf_counter() - t0
        assert bool(mx.all(mx.isfinite(o)))
        if (i0 // chunk) % keep_every == 0:
            outs.append(np.array(o))
    return np.concatenate(outs), secs


# ----------------------------------------------------------------------------------- precomputation
@dataclass
class FermionSets:
    idx: np.ndarray  # int32 [N, F] key indices per query column j (padded)
    valid: np.ndarray  # bool [N, F]
    n_valid: np.ndarray  # int [N]


def fermion_sets(bias: np.ndarray, near_w: int, k_bias: int, all_keys: bool = False) -> FermionSets:
    """F_j = {k : |j - k| <= near_w} U top-k_bias of b_jk outside the band (i-independent)."""
    N = bias.shape[0]
    if all_keys:
        idx = np.tile(np.arange(N, dtype=np.int32), (N, 1))
        return FermionSets(idx, np.ones((N, N), bool), np.full(N, N))
    off = np.arange(-near_w, near_w + 1)
    band = np.arange(N)[:, None] + off[None]
    bvalid = (band >= 0) & (band < N)
    band = np.clip(band, 0, N - 1)
    if k_bias > 0:
        bb = bias.astype(np.float64).copy()
        rows = np.repeat(np.arange(N), band.shape[1])
        bb[rows, band.ravel()] = -np.inf
        top = np.argpartition(-bb, k_bias - 1, axis=1)[:, :k_bias]
        idx = np.concatenate([band, top], 1)
        valid = np.concatenate([bvalid, np.ones_like(top, bool)], 1)
    else:
        idx, valid = band, bvalid
    return FermionSets(idx.astype(np.int32), valid, valid.sum(1))


@dataclass
class BiasFactor:
    phi: np.ndarray  # [N, r_b]
    psi: np.ndarray  # [N, r_b]
    m_b: float
    energy: float  # fraction of ||W||_F^2 captured by the rank-r_b SVD of W itself
    fit_rel_sea: float  # ||(W - phi psi^T) off F|| / ||W off F||


def _rsvd(X, r, power=2, seed=0):
    rng = np.random.default_rng(seed)
    Y = X @ rng.standard_normal((X.shape[1], r + 10))
    for _ in range(power):
        Y = X @ (X.T @ np.linalg.qr(Y)[0])
    Q = np.linalg.qr(Y)[0]
    U, S, Vt = np.linalg.svd(Q.T @ X, full_matrices=False)
    return (Q @ U)[:, :r] * S[:r], Vt[:r].T


def factor_bias(bias: np.ndarray, fs: FermionSets, r_b: int, iters: int = 4, seed: int = 0) -> BiasFactor:
    """W = exp(b - max b) ~= phi psi^T, rank r_b, fitted off the fermion entries (hard-impute iterations)."""
    m_b = float(bias.max())
    W = np.exp(bias.astype(np.float64) - m_b)
    N = W.shape[0]
    Fm = np.zeros((N, N), bool)
    rows = np.repeat(np.arange(N), fs.idx.shape[1])
    Fm[rows[fs.valid.ravel()], fs.idx.ravel()[fs.valid.ravel()]] = True
    sv = np.linalg.svd(W, compute_uv=False) if N <= 2048 else None
    energy = float((sv[:r_b] ** 2).sum() / (sv ** 2).sum()) if sv is not None else float("nan")
    Wf = np.where(Fm, 0.0, W)
    for it in range(iters):
        phi, psi = _rsvd(Wf, r_b, seed=seed + it)
        Wf = np.where(Fm, phi @ psi.T, W)
    off = ~Fm
    E = (W - phi @ psi.T)[off]
    fit = float(np.linalg.norm(E) / np.linalg.norm(W[off])) if off.any() else 0.0
    return BiasFactor(phi.astype(np.float32), psi.astype(np.float32), m_b, energy, fit)


# ----------------------------------------------------------------------------------- feature maps
def _pca_axes(kc, p):
    """kc [n, N, d] -> per-row top-p principal axes [n, d, p] (eigh of the d x d covariance)."""
    cov = mx.transpose(kc, (0, 2, 1)) @ kc
    _, E = mx.linalg.eigh(cov, stream=mx.cpu)
    return E[..., ::-1][..., :p]


def taylor2(q, kc, p, d):
    E = _pca_axes(kc, p)
    s = d ** 0.25
    a = (q @ E) / s
    c = (kc @ E) / s
    def lift(x):
        n, N, _ = x.shape
        quad = (x[..., :, None] * x[..., None, :]).reshape(n, N, p * p) / math.sqrt(2)
        return mx.concatenate([mx.ones((n, N, 1)), x, quad], -1)
    return lift(a), lift(c)


def favor(q, kc, D, d, seed=0):
    rng = np.random.default_rng(seed)
    blocks = [np.linalg.qr(rng.standard_normal((d, d)))[0] for _ in range((D + d - 1) // d)]
    Om = np.concatenate(blocks, 1)[:, :D] * np.sqrt(rng.chisquare(d, D))[None]
    Om = mx.array(Om.astype(np.float32))
    s = d ** 0.25
    def fm(x):
        x = x / s
        return mx.exp(x @ Om - 0.5 * mx.sum(x * x, -1, keepdims=True)) / math.sqrt(D)
    return fm(q), fm(kc)


# ----------------------------------------------------------------------------------- main
@dataclass
class FBConfig:
    near_w: int = 8
    k_bias: int = 32
    r_b: int = 12
    feature: str = "taylor2"  # "taylor2" | "favor" | "none" (no sea: fermions only, renormalized)
    p: int = 4  # taylor2 PCA axes
    D: int = 32  # favor features
    k_extra: int = 0  # (i, j)-dependent extra fermions (O(N^3) selection; ablation)
    extra_mode: str = "proxy"  # "proxy" (rank-4 PCA logits) | "oracle" (exact logits)
    all_keys: bool = False  # exactness limit
    chunk: int = 8
    seed: int = 0


@dataclass
class FBPrep:
    fs: FermionSets
    bf: BiasFactor | None
    seconds: float


def prepare(src, cfg: FBConfig) -> FBPrep:
    t0 = time.perf_counter()
    fs = fermion_sets(src.bias, cfg.near_w, cfg.k_bias, cfg.all_keys)
    bf = None if (cfg.all_keys or cfg.feature == "none") else factor_bias(src.bias, fs, cfg.r_b, seed=cfg.seed)
    return FBPrep(fs, bf, time.perf_counter() - t0)


def _gather_shared(x, idxF):
    """x [n, N, e], idxF [N, F] (same for every row i) -> [n, N, F, e]."""
    n = x.shape[0]
    return mx.take(x, idxF.reshape(-1), axis=1).reshape(n, idxF.shape[0], idxF.shape[1], x.shape[-1])


def _gather(x, idx, idxF, shared):
    return _gather_shared(x, idxF) if shared else _gather_rows(x, idx)


def _gather_rows(x, idx):
    """x [n, N, e], idx [n, N, F] -> [n, N, F, e] (x[i, idx[i, j, f]])."""
    n, N, F = idx.shape
    off = (mx.arange(n, dtype=mx.int32) * x.shape[1])[:, None, None]
    flat = mx.take(x.reshape(n * x.shape[1], -1), (idx + off).reshape(-1), axis=0)
    return flat.reshape(n, N, F, -1)


def fermion_boson_attention(src, cfg: FBConfig, prep: FBPrep | None = None, keep_every: int = 1):
    """Returns (O [N, N, dv] np, compute seconds, stats); ``keep_every`` as in ``dense_attention``."""
    prep = prep or prepare(src, cfg)
    N, d, dv = src.N, src.d, src.dv
    fs, bf = prep.fs, prep.bf
    bias = mx.array(src.bias)
    idxF = mx.array(fs.idx)
    validF = mx.array(fs.valid)
    biasF = mx.take_along_axis(bias, idxF, axis=1)  # [N, F]
    sea_on = bf is not None
    if sea_on:
        phi, psi, m_b = mx.array(bf.phi), mx.array(bf.psi), bf.m_b
        WF = mx.sum(phi[:, None, :] * psi[idxF], -1)  # [N, F] condensate estimate on fermion keys
        comp = mx.array((N - fs.n_valid) > 0)[None, :, None]
    else:
        m_b = float(src.bias.max())
    if cfg.k_extra > 0:
        Fdense = np.zeros((N, N), bool)
        rows = np.repeat(np.arange(N), fs.idx.shape[1])
        Fdense[rows[fs.valid.ravel()], fs.idx.ravel()[fs.valid.ravel()]] = True
        Fdense = mx.array(Fdense)
    outs, secs, n_bad = [], 0.0, 0
    for i0 in range(0, N, cfg.chunk):
        q, k, v = src.rows(i0, min(N, i0 + cfg.chunk))
        mx.eval(q, k, v)
        t0 = time.perf_counter()
        n = q.shape[0]
        kbar = mx.mean(k, axis=1, keepdims=True)
        kc = k - kbar
        s_ij = mx.sum(q * kbar, -1) / math.sqrt(d)  # [n, N]
        vext = mx.concatenate([v, mx.ones((n, N, 1))], -1)
        idx = mx.broadcast_to(idxF[None], (n,) + idxF.shape)
        val = mx.broadcast_to(validF[None], (n,) + validF.shape)
        bF = mx.broadcast_to(biasF[None], (n,) + biasF.shape)
        if cfg.k_extra > 0:
            if cfg.extra_mode == "oracle":
                sc = (q @ mx.transpose(k, (0, 2, 1))) / math.sqrt(d) + bias[None]
            else:
                E4 = _pca_axes(kc, 4)
                sc = ((q @ E4) @ mx.transpose(kc @ E4, (0, 2, 1))) / math.sqrt(d) + s_ij[..., None] + bias[None]
            sc = mx.where(Fdense[None], -mx.inf, sc)
            ex = mx.argpartition(-sc, cfg.k_extra - 1, axis=-1)[..., :cfg.k_extra].astype(mx.int32)
            idx = mx.concatenate([idx, ex], -1)
            val = mx.concatenate([val, mx.ones(ex.shape, dtype=mx.bool_)], -1)
            bF = mx.concatenate([bF, mx.take_along_axis(mx.broadcast_to(bias[None], (n, N, N)), ex, axis=-1)], -1)
        shared = cfg.k_extra == 0
        kF = _gather(k, idx, idxF, shared)  # [n, N, F, d]
        vF = _gather(vext, idx, idxF, shared)
        lam = (kF @ q[..., None])[..., 0] / math.sqrt(d) + bF - s_ij[..., None] - m_b
        lam = mx.where(val, lam, -mx.inf)
        mu = mx.maximum(mx.max(lam, -1), 0.0)
        wF = mx.exp(lam - mu[..., None])
        acc = (wF[..., None, :] @ vF)[..., 0, :]  # [n, N, dv + 1]
        if sea_on:
            if cfg.feature == "taylor2":
                fq, fk = taylor2(q, kc, cfg.p, d)
            elif cfg.feature == "favor":
                fq, fk = favor(q, kc, cfg.D, d, cfg.seed)
            else:
                raise ValueError(cfg.feature)
            Dm = fq.shape[-1]
            r = psi.shape[1]
            X = (fk[:, :, None, :] * psi[None, :, :, None]).reshape(n, N, r * Dm)
            S = mx.transpose(X, (0, 2, 1)) @ vext  # [n, r*D, e]
            S = mx.transpose(S.reshape(n, r, Dm, dv + 1), (0, 2, 1, 3)).reshape(n, Dm, r * (dv + 1))
            T = (fq @ S).reshape(n, N, r, dv + 1)
            sea = mx.sum(phi[None, :, :, None] * T, 2)
            fkF = _gather(fk, idx, idxF, shared)  # [n, N, F, D]
            if cfg.k_extra > 0:
                WFx = mx.sum(phi[None, :, None, :] * psi[ex], -1)
                WFi = mx.concatenate([mx.broadcast_to(WF[None], (n,) + WF.shape), WFx], -1)
            else:
                WFi = WF[None]
            wsea = mx.where(val, (fkF @ fq[..., None])[..., 0] * WFi, 0.0)
            sea = sea - (wsea[..., None, :] @ vF)[..., 0, :]
            sea = mx.where(comp, sea, 0.0)
            acc = acc + mx.exp(-mu)[..., None] * sea
        o = acc[..., :dv] / acc[..., dv:]
        mx.eval(o)
        secs += time.perf_counter() - t0
        ok = mx.isfinite(o)
        n_bad += int(mx.sum(~ok).item())
        if (i0 // cfg.chunk) % keep_every == 0:
            outs.append(np.array(o))
    return np.concatenate(outs), secs, dict(nonfinite=n_bad, F=int(fs.idx.shape[1]) + cfg.k_extra,
                                            prep_s=prep.seconds)


# ----------------------------------------------------------------------------------- diagnostics
def spread_certificates(src, rows: np.ndarray, tau: float = 3.0):
    """Isotropic vs 3-axis anisotropic spread bounds and the true spread, on sampled rows i (all j)."""
    d = src.d
    iso, ani, true = [], [], []
    for i in rows:
        q, k, _ = src.rows(int(i), int(i) + 1)
        q, k = q[0], k[0]
        kc = k - mx.mean(k, 0, keepdims=True)
        R = mx.max(mx.linalg.norm(kc, axis=-1))
        E = _pca_axes(kc[None], 3)[0]  # [d, 3]
        pa = kc @ E
        Ra = mx.max(mx.abs(pa), 0)
        Rp = mx.max(mx.linalg.norm(kc - pa @ E.T, axis=-1))
        qa = q @ E
        qp = mx.linalg.norm(q - qa @ E.T, axis=-1)
        iso.append(np.array(2 * mx.linalg.norm(q, axis=-1) * R / math.sqrt(d)))
        ani.append(np.array(2 * (mx.sum(mx.abs(qa) * Ra, -1) + qp * Rp) / math.sqrt(d)))
        lg = q @ kc.T / math.sqrt(d)
        true.append(np.array(mx.max(lg, -1) - mx.min(lg, -1)))
    iso, ani, true = (np.concatenate(x) for x in (iso, ani, true))
    return dict(tau=tau, iso_median=float(np.median(iso)), aniso_median=float(np.median(ani)),
                true_median=float(np.median(true)), iso_pass=float((iso <= tau).mean()),
                aniso_pass=float((ani <= tau).mean()), true_pass=float((true <= tau).mean()),
                tightening=float(np.median(ani / iso)))


def fermion_mass(src, fs: FermionSets, rows: np.ndarray) -> float:
    """Mean softmax mass carried by F_j over sampled rows i (exact logits; diagnostic only)."""
    d = src.d
    bias = mx.array(src.bias)
    Fm = np.zeros((src.N, src.N), bool)
    rr = np.repeat(np.arange(src.N), fs.idx.shape[1])
    Fm[rr[fs.valid.ravel()], fs.idx.ravel()[fs.valid.ravel()]] = True
    Fm = mx.array(Fm)
    tot = []
    for i in rows:
        q, k, _ = src.rows(int(i), int(i) + 1)
        p = mx.softmax(q[0] @ k[0].T / math.sqrt(d) + bias, axis=-1)
        tot.append(float(mx.mean(mx.sum(mx.where(Fm, p, 0.0), -1)).item()))
    return float(np.mean(tot))


__all__ = ["Explicit", "ending_reference", "dense_attention", "FermionSets", "fermion_sets", "BiasFactor",
           "factor_bias", "taylor2", "favor", "FBConfig", "FBPrep", "prepare", "fermion_boson_attention",
           "spread_certificates", "fermion_mass"]
