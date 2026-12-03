"""Numerical leakage visibility, labelled-basis witnesses, and dual anatomy."""
from __future__ import annotations

import sys
from itertools import combinations, permutations
from pathlib import Path
from threading import local

import clarabel
import numpy as np
from scipy import sparse

# Keep the certified archive read-only, including bytecode caches.
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "qutrit-tangent-key"))
from lock import B, PAULI, Lock, perp_basis  # noqa: E402

P2 = np.asarray(PAULI)
I3 = np.eye(3)
W = np.exp(2j * np.pi / 3)
VIS_TOL = 3e-6
LOCK_VERSION = 2
MARGIN_TOL = 5e-9
MASS_TOL = 1e-4


def projector(rays):
    return np.einsum("...i,...j->...ij", rays, rays.conj())


def hermitian(x):
    return (x + x.conj().swapaxes(-1, -2)) / 2


def bloch(x):
    return np.einsum("kij,...ji->...k", P2, x).real


def onb_libraries(rays):
    indices = np.array(list(combinations(range(len(rays)), 3)))
    p = projector(rays)
    cols = rays[indices].transpose(0, 2, 1)
    u, s, vh = np.linalg.svd(cols)
    qp = u @ vh
    # Archive convention omits determinant-zero polar triples.
    valid_polar = np.prod(s, axis=1) ** 2 > 1e-10
    i, j, k = indices.T
    clock_generator = p[i] + W**2 * p[j] + W * p[k]
    u, s, vh = np.linalg.svd(clock_generator)
    clock_u = u @ vh
    eigs, v = np.linalg.eig(clock_u)
    q, _ = np.linalg.qr(v)
    ic, jc = np.triu_indices(3, 1)
    clock_eig_gap = np.min(abs(eigs[:, ic] - eigs[:, jc]), axis=1)
    # The clock polar is canonical only at nonsingular generators.
    valid_clock = (s[:, -1] > 1e-9) & (clock_eig_gap > 1e-9)
    pairs = np.array(list(combinations(range(len(rays)), 2)))
    ev, pair = np.linalg.eigh(p[pairs[:, 0]] - p[pairs[:, 1]])
    return qp[valid_polar], indices[valid_polar], q[valid_clock], pair[ev[:, -1] > 1e-6], indices, qp


def bracket(solve, low=0.0, high=1.0, tolerance=VIS_TOL, low_solution=None):
    """Numerical margin bisection with both sign tests and a feasible side."""
    final_dual = None
    if low_solution is None:
        z = solve(low)
        if z is not None and z[0] >= -MARGIN_TOL:
            low_solution = z
        elif z is not None:
            return None, None, None, z
    while high - low > tolerance:
        trial = (low + high) / 2
        z = solve(trial)
        if z is None:
            # Preserve the previous documented bracket if the numerical solve failed.
            break
        if z[0] >= -MARGIN_TOL:
            low, low_solution = trial, z
        else:
            high, final_dual = trial, z
    return low, high, low_solution, final_dual


def fast_bracket(solve, low, high, low_solution=None, high_solution=None, derivative_index=2):
    """Safeguarded interpolation with a numerical bisection fallback."""
    if low_solution is None:
        low_solution = solve(low)
    if low_solution is None or low_solution[0] < -MARGIN_TOL:
        return None, None, None, high_solution
    consecutive_high = consecutive_low = 0
    anchor = (low, low_solution)
    while high - low > VIS_TOL:
        width = high-low
        location, result = anchor
        derivative = result[derivative_index]
        # The optimal objective's derivative is the pairing of primal masses
        # with dual traces. Try its Newton zero before safeguarded interpolation.
        predicted = location + result[0]/derivative if derivative > 1e-9 else None
        if predicted is not None and abs(predicted-location) < 0.4*VIS_TOL:
            trial = location + (0.85*VIS_TOL if result[0] >= -MARGIN_TOL else -0.85*VIS_TOL)
        elif predicted is not None and low+0.03*width < predicted < high-0.03*width:
            trial = predicted
        elif high_solution is not None and low_solution[0] > 0:
            a = low_solution[0] * 0.5**min(6, consecutive_high)
            b = (-high_solution[0]) * 0.5**min(6, consecutive_low)
            fraction = a/(a+b)
            trial = low + np.clip(fraction, 0.03, 0.97)*width
        else:
            trial = (low + high)/2
        if not low < trial < high:
            trial = (low+high)/2
        z = solve(trial)
        if z is None and width > VIS_TOL:
            trial = low + 0.3*width
            z = solve(trial)
        if z is None:
            break
        anchor = (trial, z)
        if z[0] >= -MARGIN_TOL:
            low, low_solution = trial, z
            consecutive_high = 0
            consecutive_low += 1
        else:
            high, high_solution = trial, z
            consecutive_low = 0
            consecutive_high += 1
    return low, high, low_solution, high_solution


class Restricted:
    """Direct sparse Clarabel SOCP for probabilistic relabelling of a fixed library."""

    def __init__(self, bases, perp, labels=None, zero_bias=False):
        self.nb, self.n = len(bases), len(perp)
        self.zero_bias = zero_bias
        self.solver = None
        self.labels = labels
        self.Q = projector(bases.transpose(0, 2, 1))
        if labels is None:
            self.bi, self.ci, self.li = np.indices((self.nb, 3, self.n)).reshape(3, -1)
        else:
            self.bi = np.repeat(np.arange(self.nb), 3)
            self.ci = np.tile(np.arange(3), self.nb)
            self.li = labels.ravel()
        self.nx = self.nb if labels is not None else len(self.li)
        col = self.bi if labels is not None else np.arange(self.nx)
        u = perp[self.li]
        q = self.Q[self.bi, self.ci]
        qperp = u.conj().swapaxes(1, 2) @ q @ u
        s = np.trace(qperp, axis1=1, axis2=2).real
        bias = bloch(qperp)
        if labels is not None:
            nr = 1
            eqs = sparse.coo_matrix((np.ones(self.nb), (np.zeros(self.nb, int), np.arange(self.nb))), shape=(1, self.nx+1))
        else:
            # Equate the three column masses within a basis, and sum first-column masses.
            nr = 2 * self.nb + 1
            is_first = self.ci == 0
            row = np.concatenate([np.zeros(sum(is_first), int), 1 + 2*self.bi[is_first], 2 + 2*self.bi[is_first], 2*self.bi[~is_first] + self.ci[~is_first]])
            cols = np.concatenate([col[is_first], col[is_first], col[is_first], col[~is_first]])
            data = np.concatenate([np.ones(sum(is_first)), -np.ones(2*sum(is_first)), np.ones(sum(~is_first))])
            eqs = sparse.coo_matrix((data, (row, cols)), shape=(nr, self.nx+1))
        key = 4*self.li
        margin_rows = 4*np.arange(self.n)
        if zero_bias:
            bias_eqs = sparse.coo_matrix((bias.ravel(), ((3*self.li[:, None] + np.arange(3)).ravel(), np.repeat(col, 3))), shape=(3*self.n, self.nx+1))
            eqs = sparse.vstack([eqs, bias_eqs], format="csc")
            nr += 3*self.n
            margin = sparse.coo_matrix(
                (np.r_[s, 2*np.ones(self.n)],
                 (np.r_[self.li, np.arange(self.n)], np.r_[col, np.repeat(self.nx, self.n)])),
                shape=(self.n, self.nx+1),
            )
            self.A = sparse.vstack([eqs, -sparse.eye(self.nx, self.nx+1), margin], format="csc")
            self.cones = [clarabel.ZeroConeT(nr), clarabel.NonnegativeConeT(self.nx + self.n)]
        else:
            rows = np.r_[key, (key[:, None] + np.arange(1, 4)).ravel(), margin_rows]
            cols = np.r_[col, np.repeat(col, 3), np.repeat(self.nx, self.n)]
            data = np.r_[s, bias.ravel(), 2*np.ones(self.n)]
            lab = sparse.coo_matrix((data, (rows, cols)), shape=(4*self.n, self.nx+1))
            self.A = sparse.vstack([eqs, -sparse.eye(self.nx, self.nx+1), lab], format="csc")
            self.cones = [clarabel.ZeroConeT(nr), clarabel.NonnegativeConeT(self.nx)] + [clarabel.SecondOrderConeT(4) for _ in perp]
        # Each variable contributes one unit of label trace to each declared label.
        stride = 1 if zero_bias else 4
        rr = nr + self.nx + stride*self.li
        # The sparse representation merges repeated (row,column) entries.
        encoded, counts = np.unique(col * self.A.shape[0] + rr, return_counts=True)
        alldata = np.repeat(np.arange(self.nx + 1), np.diff(self.A.indptr))*self.A.shape[0] + self.A.indices
        self.offset = np.searchsorted(alldata, encoded)
        assert np.array_equal(alldata[self.offset], encoded)
        self.counts = counts
        self.values = self.A.data[self.offset].copy()
        self.rhs = np.zeros(self.A.shape[0])
        self.rhs[0] = 1
        self.obj = np.zeros(self.nx+1)
        self.obj[-1] = -1

    def solve(self, v):
        self.A.data[self.offset] = self.values - 2*(1-v)/3*self.counts
        if self.solver is None:
            s = clarabel.DefaultSettings()
            s.verbose = False
            s.max_threads = 1
            s.tol_feas = s.tol_gap_abs = s.tol_gap_rel = 2e-9
            self.solver = clarabel.DefaultSolver(sparse.csc_matrix((self.nx+1, self.nx+1)), self.obj, self.A, self.rhs, self.cones, s)
        else:
            self.solver.update(A=self.A)
        z = self.solver.solve()
        if not acceptable(z):
            if z.r_prim > 2e-6 or z.r_dual > 2e-6 or abs(z.obj_val-z.obj_val_dual)>2e-7:
                self.solver = None
                return None
        # Keep independent arrays, since the solver's matrix is reused.
        x = np.asarray(z.x[:-1])
        mass = np.bincount(self.li, weights=x[self.bi] if self.labels is not None else x, minlength=self.n)
        multiplier = np.asarray(z.z[-self.n:]) if self.zero_bias else np.asarray(z.z[-4*self.n::4])
        derivative = float(2*multiplier @ mass/3)
        return float(z.x[-1]), x, derivative

    def effects(self, x):
        w = x[self.bi] if self.labels is not None else x
        result = np.zeros((self.n, 3, 3), complex)
        np.add.at(result, self.li, w[:, None, None]*self.Q[self.bi, self.ci])
        return result


def acceptable(z):
    return str(z.status) in ("Solved", "AlmostSolved") or (
        str(z.status) in ("InsufficientProgress", "MaxIterations")
        and z.r_prim < 1e-7 and z.r_dual < 1e-7
        and abs(z.obj_val - z.obj_val_dual) < 1e-7
    )


class SingleThreadLock(Lock):
    """Archive cone formulation with an explicit single-thread solver budget."""

    def solve(self, tau, strict=False):
        n = self.n
        lab = -(tau*self.A1 - self.A2) + self.ecol
        A = sparse.vstack([self.fixed_psd, lab], format="csc")
        A.sum_duplicates()
        A.sort_indices()
        b = np.zeros(A.shape[0])
        b[0] = 1
        cones = [clarabel.ZeroConeT(1)] + [clarabel.PSDTriangleConeT(6) for _ in range(self.nblocks)]
        cones += [clarabel.NonnegativeConeT(n)] + [clarabel.SecondOrderConeT(4) for _ in range(n)]
        st = clarabel.DefaultSettings()
        st.verbose = False
        st.max_threads = 1
        if strict:
            st.tol_feas = st.tol_gap_abs = st.tol_gap_rel = 1e-10
            st.reduced_tol_feas = 1e-9
            st.reduced_tol_gap_abs = st.reduced_tol_gap_rel = 1e-9
        return clarabel.DefaultSolver(sparse.csc_matrix((self.N, self.N)), self.q, A, b, cones, st).solve()


_CACHE = local()


def full_solver(rays):
    n = len(rays)
    if not hasattr(_CACHE, "models"):
        _CACHE.models = {}
    models = _CACHE.models
    if n not in models:
        models[n] = SingleThreadLock(n)
    model = models[n]
    model.prepare(rays)

    def solve(v, strict=False):
        z = model.solve((1-v)/3, strict=strict)
        if not acceptable(z):
            return None
        x = np.asarray(z.x)
        multipliers = np.asarray(z.z[-4*n:]).reshape(n, 4)
        masses = (model.L[::9] @ x)*np.sqrt(3)
        derivative = float(2*multipliers[:, 0] @ masses/3)
        return float(z.x[model.ie]), x, multipliers, derivative

    return model, solve


def effects_from_full(model, x):
    return np.einsum("nk,kij->nij", (model.L @ x).reshape(model.n, 9), B)


def measurable_visibility(effects, perp, tol=1e-9):
    masses = np.trace(effects, axis1=1, axis2=2).real
    use = masses > tol
    if not np.any(use):
        return None
    pp = perp[use]
    comp = pp.conj().swapaxes(1, 2) @ effects[use] @ pp
    return float(1 - 3*max(np.linalg.eigvalsh(comp)[:, -1]/masses[use]))


def dual_from_full(perp, result, weights):
    if result is None:
        return None
    soc = result[2]
    costs2 = soc[:, :1, None]*np.eye(2) + np.einsum("ik,kab->iab", soc[:, 1:], P2)
    # Archived Lock uses +Im in the primal coordinates, i.e. minus the Y Pauli.
    costs2 = costs2.conj()
    costs = perp @ costs2 @ perp.conj().swapaxes(1, 2)
    traces = np.trace(costs, axis1=1, axis2=2).real
    normalization = float(weights @ traces)
    return costs * (3/normalization) if normalization > 0 else None


def fidelity_bounds(rays, triple_ids, polar_all):
    """Isotropic dual upper bounds for each three-distinct-label pattern."""
    p = projector(rays)[triple_ids]
    q = projector(polar_all.transpose(0, 2, 1))
    y = hermitian(np.sum(p @ q, axis=1))
    upper = np.trace(y, axis1=1, axis2=2).real + np.linalg.eigvalsh(p - y[:, None])[:, :, -1].sum(axis=1)
    f = np.einsum("ntij,ntji->nt", p, q).real
    lower = 1 - 3*(1-f.min(axis=1))
    return lower, np.minimum(1.0, np.maximum(0.5, (upper - 1)/2 + 2e-12))


def subset_search(rays, ids, polars, unrestricted_hi, precision, budget):
    """Find k=3,4 maxima with sorted dual bounds and a total margin-call cap."""
    n = len(rays)
    lower3, upper3 = fidelity_bounds(rays, ids, polars)
    known = {tuple(row): (lo, hi) for row, lo, hi in zip(ids, lower3, upper3)}
    results = {}
    counter = 0
    for k in (3, 4):
        if k > n:
            results[k] = (None, None, None, 0)
            continue
        candidates = []
        for labels in combinations(range(n), k):
            inner = [known[triple] for triple in combinations(labels, 3)]
            lo = max(0.0, max(x[0] for x in inner))
            hi = min(unrestricted_hi, max(x[1] for x in inner)) if k == 3 else min(unrestricted_hi, max(upper3_at(ids, upper3, x) for x in combinations(labels, 3)))
            candidates.append((lo, hi, labels))
        best = max(candidates, key=lambda x: x[0])
        lo, winner = best[0], best[2]
        unresolved = []
        start = counter
        # Largest simple primal bound first gives most subsequent branches a sharp threshold.
        for candidate_lo, hi, labels in sorted(candidates, reverse=True):
            if hi <= lo + precision:
                unresolved.append(hi)
                continue
            if counter - start >= budget:
                unresolved.append(hi)
                continue
            _, direct = full_solver(rays[list(labels)])

            def solve(v):
                nonlocal counter
                if counter - start >= budget:
                    return None
                counter += 1
                return direct(v)

            probe = min(hi, lo + precision)
            result = solve(probe)
            if result is None:
                unresolved.append(hi)
                continue
            if result[0] < -MARGIN_TOL:
                unresolved.append(probe)
                if k == 3:
                    known[labels] = (candidate_lo, probe)
                continue
            a, b, _, _ = bracket(solve, probe, hi, tolerance=precision, low_solution=result)
            unresolved.append(b)
            if k == 3:
                known[labels] = (a, b)
            if a > lo:
                lo, winner = a, labels
        results[k] = (lo, max(lo, max(unresolved)), winner, counter-start)
    return results


def upper3_at(ids, upper, target):
    return upper[np.flatnonzero((ids == target).all(axis=1))[0]]


def split_triple(mats, rank_tol=1e-7):
    """Construct a labelled ONB decomposition of a unit-mass trace-one triple."""
    results = []
    pending = [(1.0, hermitian(mats))]
    while pending:
        weight, effects = pending.pop()
        e, v = np.linalg.eigh(effects)
        if len(results) + len(pending) > 120:
            return None
        r = np.sum(e > rank_tol, axis=1)
        if np.max(r) == 1:
            raw = v[:, :, -1].T
            left, _, right = np.linalg.svd(raw)
            results.append((weight, left @ right))
            continue
        if np.min(r) == 1:
            i = int(np.argmin(r))
            j, k = [x for x in range(3) if x != i]
            u = v[i, :, -1]
            plane = perp_basis(u)
            eval2, ev2 = np.linalg.eigh(plane.conj().T @ effects[j] @ plane)
            amount = np.clip((1 + eval2[1]-eval2[0])/2, 0, 1)
            basis = np.zeros((3, 3), complex)
            basis[:, i] = u
            basis[:, [j, k]] = plane @ ev2[:, ::-1]
            results.append((weight*amount, basis))
            switched = basis.copy()
            switched[:, [j, k]] = basis[:, [k, j]]
            results.append((weight*(1-amount), switched))
            continue
        perturbations = []
        ranges = []
        for label, (values, vectors, rank) in enumerate(zip(e, v, r)):
            vectors = vectors[:, -rank:]
            for a in range(rank):
                for b in range(a, rank):
                    h = np.outer(vectors[:, a], vectors[:, b].conj())
                    options = [h] if a == b else [h + h.conj().T, 1j*(h - h.conj().T)]
                    for mat in options:
                        component = np.zeros((3, 3, 3), complex)
                        component[label] = mat
                        perturbations.append(component)
            ranges.append((values[-rank:], vectors))
        basis = np.array(perturbations)
        traces = np.trace(basis, axis1=2, axis2=3).real
        full = np.einsum("xij,kji->kx", basis.sum(axis=1), B).real
        constraints = np.vstack((traces.T, full))
        _, singular_values, vh = np.linalg.svd(constraints, full_matrices=True)
        if vh.shape[0] <= np.sum(singular_values > 1e-7):
            return None
        direction = np.einsum("x,xkij->kij", vh[-1], basis)
        standardized = np.concatenate([
            np.linalg.eigvalsh((vectors.conj().T @ matrix @ vectors) / np.sqrt(values[:, None]*values))
            for matrix, (values, vectors) in zip(direction, ranges)
        ])
        if standardized.min() >= -1e-10 or standardized.max() <= 1e-10:
            return None
        plus = -1 / standardized.min()
        minus = 1 / standardized.max()
        pending.append((weight*minus/(plus+minus), effects+plus*direction))
        pending.append((weight*plus/(plus+minus), effects-minus*direction))
    return results


def onb_decomposition(x, n, rays, prune_tol=1e-7, rank_tol=1e-7, repair=False):
    """Decompose numerical normalized triple and binary blocks."""
    tr = list(combinations(range(n), 3))
    pr = list(permutations(range(n), 2))
    groups = []
    offset = 0
    for labels in tr:
        mass = float(x[offset])
        a = x[offset+1:offset+9]
        b = x[offset+9:offset+17]
        offset += 17
        if mass <= 1e-9:
            continue
        m = I3/3 + np.einsum("ak,kij->aij", np.array([a, b, -a-b])/mass, B[1:])
        # Near inactive blocks can have noticeably larger relative residuals.
        if mass < prune_tol:
            continue
        if repair:
            min_eigen = np.min(np.linalg.eigvalsh(m))
            if min_eigen < 0:
                retained = 1 / (1 - 3*min_eigen)
                m = retained*m + (1-retained)*I3/3
        parts = split_triple(m, rank_tol)
        if parts is None:
            if mass > 1e-5:
                return None
            raw = np.linalg.eigh(m)[1][:, :, -1].T
            u, _, vh = np.linalg.svd(raw)
            parts = [(1.0, u @ vh)]
        groups.extend((mass*w, labels, basis) for w, basis in parts)
    for a, b in pr:
        mass = float(x[offset])
        coords = x[offset+1:offset+9]
        offset += 9
        if mass <= 1e-9:
            continue
        m = I3/3 + np.einsum("k,kij->ij", coords/mass, B[1:])
        eig, u = np.linalg.eigh(m)
        for pos, e in enumerate(eig):
            if e > 1e-9:
                groups.append((mass*e, (a, b, b), u[:, np.roll(np.arange(3), -pos)]))
    for i in range(n):
        if x[offset+i] > 1e-9:
            groups.append((float(x[offset+i]), (i, i, i), np.column_stack((rays[i], perp_basis(rays[i])))))
    return groups


PERMS = np.asarray(list(permutations(range(3))))


def squared_onb_alignment(a, b):
    overlap = np.abs(a.conj().swapaxes(-1, -2) @ b)**2
    return overlap[..., np.arange(3), PERMS].sum(axis=-1).max(axis=-1)/3


def trace_summary(out, name, values):
    for suffix, agg in (("min", np.min), ("mean", np.mean), ("max", np.max)):
        out[name + "_" + suffix] = float(agg(values)) if len(values) else None


def finite_cov(a, b):
    if len(a) < 2 or np.std(a) < 1e-10 or np.std(b) < 1e-10:
        return None
    return float(np.corrcoef(a, b)[0, 1])


def complex_pair(x):
    return np.stack((x.real, x.imag), axis=-1).tolist()


def primal_anatomy(out, certificate, x, model, rays, perp, weights, families, v):
    effects = effects_from_full(model, x)
    masses = np.trace(effects, axis1=1, axis2=2).real
    m = masses > MASS_TOL
    comp = perp.conj().swapaxes(1, 2) @ effects @ perp
    s = np.trace(comp[m], axis1=1, axis2=2).real/masses[m]
    b = bloch(comp[m])/masses[m, None]
    bn = np.linalg.norm(b, axis=1)
    tm = masses[m]
    t_norm = tm/tm.sum()
    out.update(active_support_k_opt=int(m.sum()), mass_entropy_t=float(-t_norm @ np.log(t_norm)),
               t_min=float(tm.min()), t_max=float(tm.max()), corr_t_c=finite_cov(masses, weights),
               bias_ratio_mean=float(np.mean(np.divide(bn, s, out=np.zeros_like(s), where=s > 1e-12))),
               tight_label_count=int(np.sum(abs(s + bn - 2*(1-v)/3) < 1e-4)))
    trace_summary(out, "s_bar", s)
    trace_summary(out, "bias_norm", bn)
    certificate.update(
        masses=masses.tolist(), effects=complex_pair(effects), perp=complex_pair(perp),
        conditional_s=[float(np.trace(comp[i]).real/masses[i]) if m[i] else None for i in range(len(rays))],
        conditional_bias=[(bloch(comp[i])/masses[i]).tolist() if m[i] else None for i in range(len(rays))],
    )
    n = len(rays)
    tr = list(combinations(range(n), 3))
    pr = list(permutations(range(n), 2))
    tx = x[:17*len(tr):17]
    px = x[17*len(tr):17*len(tr)+9*len(pr):9]
    sx = x[17*len(tr)+9*len(pr):-1]
    pattern = np.maximum([tx.sum(), px.sum(), sx.sum()], 0)
    pattern /= pattern.sum()
    out.update({f"opt_basis_pattern_{k}": float(a) for k, a in zip((3, 2, 1), pattern)})
    out["opt_basis_pattern_3_2_1"] = pattern.tolist()
    graph = np.zeros((n, n))
    for labels, mass in zip(tr + pr, np.r_[tx, px]):
        if mass > MASS_TOL:
            for i, j in combinations(labels, 2):
                graph[i, j] += mass
                graph[j, i] += mass
    adjacency = graph[m][:, m]
    deg = adjacency.sum(axis=0)
    norm_deg = np.sqrt(deg)
    scale = norm_deg[:, None]*norm_deg
    normalized = np.divide(adjacency, scale, out=np.zeros_like(adjacency), where=scale>0)
    laplacian = np.diag(deg > 0) - normalized
    edges = adjacency > 0
    out.update(cooccurrence_density=float(edges.sum()/(len(tm)*(len(tm)-1))) if len(tm)>1 else None,
               cooccurrence_gap=float(np.linalg.eigvalsh(laplacian)[1]) if len(tm)>1 else None,
               cooccurrence_triangles=int(np.trace(edges.astype(int) @ edges @ edges)//6))
    out.update(opt_basis_count=None, opt_basis_tilt_to_polar=None, tilt_to_clock=None, tilt_to_pair=None)
    certificate["basis_decomposition_status"] = "unresolved"
    for prune_tol, rank_tol, repair in ((1e-7, 1e-7, False), (1e-9, 1e-9, True)):
        groups = onb_decomposition(x, n, rays, prune_tol, rank_tol, repair)
        if not groups:
            continue
        w = np.asarray([a[0] for a in groups])
        q = np.asarray([a[2] for a in groups])
        # Reconstruct the effects to verify the numerical decomposition before using it.
        reported = np.zeros_like(effects)
        tags = np.asarray([a[1] for a in groups])
        np.add.at(reported, tags.ravel(), (w[:, None, None, None]*projector(q.transpose(0, 2, 1))).reshape(-1, 3, 3))
        error = float(np.max(abs(reported - effects)))
        certificate["onb_effect_residual"] = error
        if error > 1e-6:
            continue
        certificate["basis_decomposition_status"] = "reconstructed_numerical"
        certificate["onb_weights"] = w.tolist()
        certificate["onb_labels"] = tags.tolist()
        certificate["onb_matrices"] = complex_pair(q)
        pool = []
        pool_weights = []
        for mass, basis in zip(w, q):
            if pool:
                hit = int(np.argmax(scores := squared_onb_alignment(np.asarray(pool), basis)))
                if scores[hit] > 1-1e-10:
                    pool_weights[hit] += mass
                    continue
            pool.append(basis)
            pool_weights.append(mass)
        out["opt_basis_count"] = int(np.sum(np.asarray(pool_weights)>MASS_TOL))
        q = np.asarray(pool)
        w = np.asarray(pool_weights)
        for key, library in zip(("opt_basis_tilt_to_polar", "tilt_to_clock", "tilt_to_pair"), families):
            if len(library):
                aln = squared_onb_alignment(q[:, None], library[None, :]).max(axis=1)
                out[key] = float(np.average(np.sqrt(np.maximum(1-aln, 0)), weights=w))
        break
    return masses, comp


def dual_anatomy(out, certificate, costs, rays, perp, comp, masses, v):
    if costs is None:
        return
    m = np.trace(costs, axis1=1, axis2=2).real
    use = m > 1e-8
    a = bloch(perp.conj().swapaxes(1, 2) @ costs @ perp)
    norm = np.linalg.norm(a, axis=1)
    aniso = np.clip(norm[use]/m[use], 0, 1)
    trace_summary(out, "dual_aniso", aniso)
    sorted_m = np.sort(m[use])
    eigen = np.linalg.eigvalsh(np.einsum("aij,bji->ab", costs, costs).real).clip(min=0)
    rank = int(np.sum(eigen > 1e-9*eigen[-1]))
    positive = eigen[-rank:]
    freq = positive / positive.sum()
    out.update(dual_m_min=float(m.min()), dual_s_max=float(m.max()),
               dual_max_adj_ratio=float(np.max(sorted_m[1:]/sorted_m[:-1])) if len(sorted_m)>1 else None,
               dual_rank1_count=int((aniso>0.9).sum()), dual_gram_rank_eff=float(np.exp(-freq @ np.log(freq))),
               dual_gram_rank=rank, dual_gram_cond=float(positive[-1]/positive[0]),
               dual_gram_is_singular=rank < len(costs))
    if comp is not None:
        b = bloch(comp)
        bn = np.linalg.norm(b, axis=1)
        both = use & (norm > 1e-8) & (bn > 1e-8) & (masses > MASS_TOL)
        out["dual_bias_cosine"] = float(np.mean(np.sum(a[both]*b[both], axis=1)/(norm[both]*bn[both]))) if np.any(both) else None
    overlap = abs(rays.conj() @ rays.T)**2
    np.fill_diagonal(overlap, -1)
    neighbor = rays[overlap.argmax(axis=1)]
    uv = np.einsum("iua,iu->ia", perp.conj(), neighbor)
    d = bloch(projector(uv))
    dn = np.linalg.norm(d, axis=1)
    both = use & (norm > 1e-7*m) & (dn > 1e-8)
    out["dual_neighbor_cosine"] = float(np.mean(np.sum(a[both]*d[both], axis=1)/(norm[both]*dn[both]))) if np.any(both) else None
    diff = costs[:, None] - costs[None, :]
    surplus = (1-v)/3 * (m[:, None] + 2*m[None, :]) - m[None, :] - np.linalg.eigvalsh(diff)[:, :, 0]
    np.fill_diagonal(surplus, -np.inf)
    out["binary_max_surplus"] = float(np.max(surplus))
    certificate["dual_costs"] = complex_pair(costs)


def planted_antipodal(rays, perp, costs):
    """Closed-form maximization over planted rays and antipodal labelled pairs."""
    s = np.trace(costs, axis1=1, axis2=2).real
    planted = np.einsum("ui,aij,uj->ua", rays.conj(), costs, rays).real
    b = perp[:, None].conj().swapaxes(-1, -2) @ costs[None, :] @ perp[:, None]
    trace = np.trace(b, axis1=-1, axis2=-2).real
    bvec = bloch(b)
    gap = np.linalg.norm(bvec[:, :, None] - bvec[:, None, :], axis=-1)
    pair_cost = (trace[:, :, None] + trace[:, None, :] - gap)/2
    denom = s[:, None, None] + s[None, :, None] + s[None, None, :]
    cost = planted[:, :, None, None] + pair_cost[:, None, :, :]
    scaled = np.divide(cost, denom, out=np.full_like(cost, np.inf), where=denom>1e-8)
    return float(1 - 3*np.min(scaled))


def analyze_visibility(rays, weights, v_true=None):
    """Return scalar atlas fields and numerical leakage witness data for one frame."""
    perp = np.asarray([perp_basis(r) for r in rays])
    pol, labels, clock, pair, _, _ = onb_libraries(rays)
    combined = np.concatenate((pol, pair))
    models = [
        ("v_polar84_intended", pol, labels, False),
        ("v_polar84_relabel", pol, None, False),
        ("v_120_polar_pair_relabel", combined, None, False),
        ("v_120_zero_bias", combined, None, True),
        ("v_clock84_relabel", clock, None, False),
        ("v_pair36_relabel", pair, None, False),
    ]
    out = {"lock_schema_version": LOCK_VERSION, "polar_library_size": len(pol),
           "clock_library_size": len(clock), "pair_library_size": len(pair)}
    cert = {}
    for key, library, assigned, zero in models:
        lo, hi, witness, _ = (None, None, None, None)
        if len(library):
            fit = Restricted(library, perp, assigned, zero)
            high = 1.0
            if key == "v_120_zero_bias" and out.get("v_120_polar_pair_relabel_hi") is not None:
                high = out["v_120_polar_pair_relabel_hi"]
            guess = out.get("v_polar84_intended_lo", 0) or 0
            if key in ("v_pair36_relabel", "v_clock84_relabel", "v_120_zero_bias"):
                guess = 0
            lo, hi, witness, _ = fast_bracket(fit.solve, low=guess, high=high)
            if witness is not None:
                fx = fit.effects(witness[1])
                vv = measurable_visibility(fx, perp, tol=1e-4)
                out[key+"_primal_effect_value"] = vv
                out[key+"_margin"] = witness[0]
                lpx = perp.conj().swapaxes(1, 2) @ fx @ perp
                bias_res = float(np.max(abs(bloch(lpx))))
                if zero:
                    out["zero_bias_residual"] = bias_res
                    cert["zero_bias_effects"] = complex_pair(fx)
                    keep = np.flatnonzero(witness[1] > 1e-10)
                    cert["zero_bias_assignment_columns"] = keep.tolist()
                    cert["zero_bias_assignment_masses"] = witness[1][keep].tolist()
        out[key] = lo if lo is None or hi-lo <= 2e-5 else None
        out[key+"_lo"], out[key+"_hi"] = lo, hi
    relab = out["v_120_polar_pair_relabel"]
    zb = out["v_120_zero_bias"]
    out["zero_bias_gap"] = max(0.0, relab-zb) if relab is not None and zb is not None else None
    lows = [out[key+"_lo"] for key, *_ in models if out[key+"_lo"] is not None]
    lower = max(lows, default=0.0)
    model, solve = full_solver(rays)
    lower = max(0, lower - 2e-7)
    high = 1.0
    upper_dual = None
    initial = None
    probes = (v_true, lower + 0.004) if v_true is not None else (lower + 0.004,)
    for v in probes:
        if not lower < v < high:
            continue
        result = solve(v)
        if result is None:
            continue
        if result[0] >= -MARGIN_TOL:
            lower, initial = v, result
        else:
            high, upper_dual = v, result
    lo, hi, psol, dsol = fast_bracket(solve, lower, high, low_solution=initial, high_solution=upper_dual, derivative_index=3)
    if psol is None and lower > 0:
        lo, hi, psol, dsol = fast_bracket(solve, max(0, lower-1e-4), high, high_solution=upper_dual, derivative_index=3)
    if dsol is None:
        dsol = upper_dual
    if psol is not None:
        def kernel_residual(v, result):
            effects = effects_from_full(model, result[1])
            m = np.trace(effects, axis1=-2, axis2=-1).real
            comp = perp.conj().transpose(0, 2, 1) @ effects @ perp
            return float(np.max(np.linalg.eigvalsh(comp)[:, -1] - (1-v)*m/3))

        residual = kernel_residual(lo, psol)
        if residual > 2e-8:
            original_lo = lo
            for shift in (0, 4e-7, 2e-6, 5e-6):
                test_v = original_lo-shift
                replacement = solve(test_v, strict=True)
                if replacement is None:
                    continue
                tested_residual = kernel_residual(test_v, replacement)
                if tested_residual < residual:
                    lo, psol, residual = test_v, replacement, tested_residual
                if residual <= 2e-8:
                    break
        cert["kernel_eigenvalue_violation"] = residual
    out.update(v_leakage_unrestricted=lo if lo is None or hi-lo <= 2e-5 else None,
               v_leakage_unrestricted_lo=lo, v_leakage_unrestricted_hi=hi)
    if psol is not None:
        masses, comp = primal_anatomy(out, cert, psol[1], model, rays, perp, weights, (pol, clock, pair), lo)
        # At the chosen resolution a high-side dual may be absent when the direct
        # visibility already gives a close upper bound.
        g = dual_from_full(perp, dsol if dsol is not None else psol, weights)
        if g is not None:
            dual_anatomy(out, cert, g, rays, perp, comp, masses, hi if dsol is not None else lo)
            out["v_bloch_antipodal"] = planted_antipodal(rays, perp, g)
        out["v_bloch_antipodal_isotropic"] = planted_antipodal(rays, perp, (I3-projector(rays))/2)
    return out, cert
