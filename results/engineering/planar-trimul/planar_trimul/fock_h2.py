"""Theorem 1: bosonic Fock-space kernel contraction (Fock-H^2) for gated operands of a low-rank state.

Setting. The pair state is stored compressed, z(i, k, :) = sum_{p,q} U[i,p] G[p,q,:] V[k,q] with
fundamental rank r_Z. Every gated operand entry is then a fixed function of the two coordinate
vectors u_i, v_k in R^{r_Z}:

    A_c(i, k) = sigmoid(w_gc . LN z(i,k)) * (w_ac . LN z(i,k)) = F_c(u_i, v_k).

Entrywise products of such fields raise the operand rank combinatorially (degree m in r_Z variables
spans C(r_Z + m - 1, m) monomials: the occupation count of m bosons in r_Z modes). Fock-H^2 does
not discover these modes by an SVD of the N x N operand. It uses the truncated symmetric Fock space
of the coordinates, i.e. the polynomials of total degree <= m in u (dimension
D = C(r_Z + m, m) = sum_{j<=m} C(r_Z + j - 1, j)), as an analytic, channel-shared basis:

    A_c ~= Phi C_A,c Psi^T,   B_c ~= Phi C_B,c Psi^T,   Y_c = A_c B_c^T ~= Phi (C_A,c C_B,c^T) Phi^T,

with Phi, Psi orthonormal bases of the lifted coordinates (Psi^T Psi = I removes the k sum). The
cores C are fitted either by the orthogonal projection Phi^T A Psi (needs the dense operand) or by a
skeleton fit on |I| x |J| sampled entries evaluated directly from the compressed state (no N x N
operand is formed; O(N D^2) work plus the N^2 D output).

Identities used and verified (tests/test_v6_theorems.py):
  * reproducing kernel of the weighted lift:  Phi_m(u) . Phi_m(w) = (1 + u . w)^m;
  * exactness: r_Z = N, m >= 1 spans R^N, so the projection and the skeleton fit are exact.
Negative result (Proposition 1.3 in RESULTS_V6.md): the contraction over k needs the moment matrix
sum_k Phi(v_k) Phi(v_k)^T, which is NOT a function of the r_Z x r_Z Gram V^T V; two coordinate sets
with the same Gram have different moments (``gram_power_counterexample``). So the D-dimensional lift
must be formed (as N x D, never N^2 x D); the r_Z x r_Z Gram power G^{(.)m} alone cannot replace it.

LayerNorm and sigmoid surrogates: ``exp_sum_fit`` (Braess-Hackbusch type exponential sum for
t^{-1/2}) and ``sigmoid_cheb`` (Chebyshev interpolant) are provided and measured; in the skeleton fit
the exact LN and sigmoid are cheaper and exact, so the surrogates only add error (reported).
"""
from __future__ import annotations

import itertools
import math
from dataclasses import dataclass

import numpy as np
import torch

from .stress_bench import BlockWeights, layer_norm


# ----------------------------------------------------------------------------------- scalar surrogates
@dataclass
class ExpSum:
    omega: np.ndarray
    alpha: np.ndarray
    lo: float
    hi: float
    max_abs_scaled: float  # max |x^{-1/2} - sum| on x = t / lo in [1, hi/lo] (Braess-Hackbusch norm)
    max_rel: float  # max |t^{1/2} sum - 1| on [lo, hi]

    def __call__(self, t):
        t = np.asarray(t, dtype=np.float64)
        return (self.omega * np.exp(-np.multiply.outer(t, self.alpha))).sum(-1)


def exp_sum_fit(P: int = 4, lo: float = 0.05, hi: float = 50.0, n_grid: int = 600, seed: int = 0,
                maxiter: int = 200) -> ExpSum:
    """Minimax fit of t^{-1/2} by sum_p omega_p exp(-alpha_p t) on [lo, hi].

    Work on x = t / lo in [1, R], R = hi / lo, f(x) = x^{-1/2} (the Braess-Hackbusch normalization).
    For fixed exponents the best omega in the max norm is a linear program on a log grid; the
    exponents are searched globally (differential evolution over log alpha). Errors are then
    evaluated on a 20000-point grid. Returns coefficients for t: omega / sqrt(lo), alpha / lo."""
    from scipy.optimize import differential_evolution, linprog
    R = hi / lo
    xs = np.exp(np.linspace(0, np.log(R), n_grid))
    fs = xs ** -0.5

    def lp(la):
        E = np.exp(-np.outer(xs, np.exp(la)))
        c = np.r_[np.zeros(P), 1.0]
        Aub = np.r_[np.c_[E, -np.ones(n_grid)], np.c_[-E, -np.ones(n_grid)]]
        res = linprog(c, A_ub=Aub, b_ub=np.r_[fs, -fs], bounds=[(None, None)] * P + [(0, None)], method="highs")
        return (res.fun, res.x[:P]) if res.status == 0 else (1e3, None)

    best = differential_evolution(lambda la: lp(np.sort(la))[0], [(-12.0, 1.5)] * P, seed=seed, tol=1e-12,
                                  maxiter=maxiter, polish=False)
    la = np.sort(best.x)
    _, w = lp(la)
    a = np.exp(la)
    x = np.exp(np.linspace(0, np.log(R), 20000))
    max_abs = float(np.abs(np.exp(-np.outer(x, a)) @ w - x ** -0.5).max())
    omega_t, alpha_t = w / math.sqrt(lo), a / lo
    t = lo * x
    max_rel = float(np.abs(np.sqrt(t) * (np.exp(-np.outer(t, alpha_t)) @ omega_t) - 1).max())
    return ExpSum(omega_t, alpha_t, lo, hi, max_abs, max_rel)


@dataclass
class ChebSigmoid:
    coef: np.ndarray
    L: float
    deg: int
    max_abs: float

    def __call__(self, g):
        from numpy.polynomial import chebyshev as C
        return C.chebval(np.clip(np.asarray(g, dtype=np.float64), -self.L, self.L) / self.L, self.coef)


def sigmoid_cheb(deg: int = 5, L: float = 6.0) -> ChebSigmoid:
    """Chebyshev interpolant of sigmoid on [-L, L] (near minimax; odd part only beyond the constant)."""
    from numpy.polynomial import chebyshev as C
    p = C.Chebyshev.interpolate(lambda s: 1 / (1 + np.exp(-L * s)), deg)
    s = np.linspace(-1, 1, 20001)
    err = float(np.abs(p(s) - 1 / (1 + np.exp(-L * s))).max())
    return ChebSigmoid(p.coef, L, deg, err)


# ----------------------------------------------------------------------------------- Fock lift
def fock_dim(r: int, m: int) -> int:
    return math.comb(r + m, m)


def fock_features(X: torch.Tensor, m: int) -> torch.Tensor:
    """Weighted monomials of total degree <= m: Phi(u) . Phi(w) = (1 + u . w)^m.  X [N, r] -> [N, C(r+m, m)].

    Monomial u^alpha (|alpha| = j) carries the weight sqrt(C(m, j) j! / alpha!)."""
    N, r = X.shape
    cols = [torch.full((N,), 1.0, dtype=X.dtype, device=X.device)]
    for j in range(1, m + 1):
        for combo in itertools.combinations_with_replacement(range(r), j):
            counts = np.bincount(combo, minlength=r)
            wgt = math.comb(m, j) * math.factorial(j) / np.prod([math.factorial(c) for c in counts])
            col = X[:, combo[0]].clone()
            for t in combo[1:]:
                col = col * X[:, t]
            cols.append(math.sqrt(wgt) * col)
    return torch.stack(cols, 1)


def orth(X: torch.Tensor, tol: float = 1e-7) -> torch.Tensor:
    """Orthonormal basis of the column span (float64 SVD, numerical rank by relative tolerance)."""
    U, S, _ = torch.linalg.svd(X.double(), full_matrices=False)
    k = int((S > tol * S[0]).sum())
    return U[:, :k].to(X.dtype)


def gram_power_counterexample(N: int = 64, r: int = 4, m: int = 2, seed: int = 0) -> dict:
    """Two coordinate sets V and Q V (Q orthogonal N x N) have the same Gram V^T V but different
    degree-m moment matrices sum_k Phi(v_k) Phi(v_k)^T: the k-contraction is not a function of the Gram."""
    g = torch.Generator().manual_seed(seed)
    V = torch.randn(N, r, generator=g, dtype=torch.float64)
    Q = torch.linalg.qr(torch.randn(N, N, generator=g, dtype=torch.float64)).Q
    V2 = Q @ V
    F1, F2 = fock_features(V, m), fock_features(V2, m)
    M1, M2 = F1.T @ F1, F2.T @ F2
    return dict(gram_diff=float((V.T @ V - V2.T @ V2).norm() / (V.T @ V).norm()),
                moment_diff=float((M1 - M2).norm() / M1.norm()))


# ----------------------------------------------------------------------------------- compressed state
@dataclass
class CompressedState:
    U: torch.Tensor  # [N, r] orthonormal
    G: torch.Tensor  # [r, r, c_z]
    V: torch.Tensor  # [N, r] orthonormal

    def entries(self, I, J) -> torch.Tensor:
        """z(I, J, :) from the compressed form -> [|I|, |J|, c_z]."""
        return torch.einsum("ip,pqc,kq->ikc", self.U[I], self.G, self.V[J])

    def dense(self) -> torch.Tensor:
        return torch.einsum("ip,pqc,kq->ikc", self.U, self.G, self.V)


def compress_state(Z: torch.Tensor, r: int) -> CompressedState:
    """Channel-stacked (HOSVD-type) rank-r compression of z [N, N, c_z]: shared U, V across channels."""
    Zc = Z.permute(2, 0, 1)
    Gr = torch.einsum("cik,cjk->ij", Zc, Zc)
    Gc = torch.einsum("cik,cil->kl", Zc, Zc)
    U = torch.linalg.eigh(Gr.double())[1].flip(-1)[:, :r].to(Z.dtype)
    V = torch.linalg.eigh(Gc.double())[1].flip(-1)[:, :r].to(Z.dtype)
    G = torch.einsum("ip,ikc,kq->pqc", U, Z, V)
    return CompressedState(U, G, V)


def gate_entries(z: torch.Tensor, W: BlockWeights, surrogate: tuple | None = None):
    """Gated operand entries from z [..., c_z] -> a, b [C, ...]. ``surrogate = (exp_sum, cheb)`` replaces
    t^{-1/2} (LN gain) and sigmoid by their fitted expansions (measured, not used by default)."""
    if surrogate is None:
        zn = layer_norm(z)
        a = torch.sigmoid(zn @ W.Wga.T) * (zn @ W.Wa.T)
        b = torch.sigmoid(zn @ W.Wgb.T) * (zn @ W.Wb.T)
    else:
        es, ch = surrogate
        zc = z - z.mean(-1, keepdim=True)
        t = zc.pow(2).mean(-1, keepdim=True) + 1e-5
        gain = torch.from_numpy(es(t.double().numpy())).to(z.dtype)
        zn = zc * gain
        sg = lambda s: torch.from_numpy(ch(s.double().numpy())).to(z.dtype)  # noqa: E731
        a = sg(zn @ W.Wga.T) * (zn @ W.Wa.T)
        b = sg(zn @ W.Wgb.T) * (zn @ W.Wb.T)
    perm = (a.dim() - 1,) + tuple(range(a.dim() - 1))
    return a.permute(*perm).contiguous(), b.permute(*perm).contiguous()


def select_rows(Phi: torch.Tensor, n: int, seed: int = 0) -> torch.Tensor:
    """QDEIM rows (column-pivoted QR of Phi^T) topped up with distinct random rows to n."""
    from scipy.linalg import qr
    D = Phi.shape[1]
    _, _, piv = qr(Phi.double().numpy().T, pivoting=True, mode="economic")
    pick = list(piv[:D])
    rest = np.setdiff1d(np.arange(Phi.shape[0]), pick)
    rng = np.random.default_rng(seed)
    extra = rng.choice(rest, max(0, min(n, Phi.shape[0]) - D), replace=False) if len(rest) else []
    return torch.as_tensor(np.sort(np.concatenate([pick, extra]).astype(np.int64)))


@dataclass
class FockH2Result:
    Y: torch.Tensor  # [C, N, N]
    D: int  # lifted (Fock) dimension actually used
    rZ: int
    m: int
    n_samples: int
    timings: dict


def fock_h2(state: CompressedState, W: BlockWeights, m: int = 2, fit: str = "skeleton",
            oversample: float = 2.0, seed: int = 0, A=None, B=None, surrogate=None,
            factored: bool = False) -> FockH2Result:
    """Fock-H^2 outgoing contraction Y_c = A_c B_c^T for the gated operands of a compressed state.

    fit = "skeleton": cores from sampled entries evaluated from ``state`` (no N x N operand);
    fit = "project":  cores Phi^T A Psi from dense operands A, B (best approximation in the Fock span).
    factored = True returns Y as (Phi, K) with Y_c = Phi K_c Phi^T (rank D) instead of N x N."""
    import time
    t0 = time.perf_counter()
    N, rZ = state.U.shape
    s = N ** 0.5
    Phi = orth(fock_features(state.U * s, m))
    Psi = orth(fock_features(state.V * s, m))
    t1 = time.perf_counter()
    if fit == "project":
        CA = Phi.T @ A @ Psi
        CB = Phi.T @ B @ Psi
        n_s = N
    elif fit == "skeleton":
        n_s = int(min(N, math.ceil(oversample * max(Phi.shape[1], Psi.shape[1]))))
        I = select_rows(Phi, n_s, seed)
        J = select_rows(Psi, n_s, seed + 1)
        a, b = gate_entries(state.entries(I, J), W, surrogate)
        PI = torch.linalg.pinv(Phi[I].double()).to(a.dtype)
        PJ = torch.linalg.pinv(Psi[J].double()).to(a.dtype)
        CA = PI @ a @ PJ.T
        CB = PI @ b @ PJ.T
    else:
        raise ValueError(fit)
    K = CA @ CB.transpose(-1, -2)
    t2 = time.perf_counter()
    if factored:
        Y = (Phi, K)
    else:
        Y = Phi @ K @ Phi.T
    t3 = time.perf_counter()
    return FockH2Result(Y, Phi.shape[1], rZ, m, n_s, dict(lift_s=t1 - t0, cores_s=t2 - t1, output_s=t3 - t2))


__all__ = ["ExpSum", "exp_sum_fit", "ChebSigmoid", "sigmoid_cheb", "fock_dim", "fock_features", "orth",
           "gram_power_counterexample", "CompressedState", "compress_state", "gate_entries", "select_rows",
           "FockH2Result", "fock_h2"]
