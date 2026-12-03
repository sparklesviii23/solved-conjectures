"""Independently test exact-zero-bias feasibility with one HiGHS LP per frame."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import warnings

from atlas_io import DATA, dump, frames, np
from scipy.optimize import OptimizeWarning, linprog
from scipy.sparse import coo_matrix

from visibility import onb_libraries


SOLVER_TOL = 1e-9
REPLAY_TOL = 1e-8


def tangent_basis(ray):
    Q, _ = np.linalg.qr(np.column_stack((ray, np.eye(3))))
    return Q[:, 1:]


def bias_entries(M):
    return np.stack((2 * M[..., 0, 1].real, -2 * M[..., 0, 1].imag,
                     (M[..., 0, 0] - M[..., 1, 1]).real), axis=-1)


def solve(task):
    frame, target = task
    frame_id, rays, _ = frame
    polar, _, _, pair, _, _ = onb_libraries(rays)
    bases = np.concatenate((polar, pair))
    B = len(bases)
    n = len(rays)
    if not B:
        return dict(frame_id=frame_id, accepted=False, solver_status="empty_library")
    q = bases.transpose(0, 2, 1)
    u = np.array([tangent_basis(ray) for ray in rays])
    kernels = np.einsum("ija,bcj->bcia", u.conj(), q)
    trace = (abs(kernels)**2).sum(axis=-1)
    matrices = kernels[..., :, None] * kernels[..., None, :].conj()
    bias = bias_entries(matrices)

    bi, ci, li = np.indices((B, 3, n)).reshape(3, -1)
    ix = np.arange(len(bi))
    f, s, t = ci == 0, ci == 1, ci == 2
    eqrows = np.r_[2*bi[f|s], 2*bi[f|t]+1, np.full(f.sum(), 2*B),
                   *[2*B+1+3*li+k for k in range(3)]]
    eqcols = np.r_[ix[f|s], ix[f|t], ix[f], ix, ix, ix]
    eqvals = np.r_[np.where(f[f|s], 1, -1), np.where(f[f|t], 1, -1),
                   np.ones(f.sum()), *[bias[..., k].ravel() for k in range(3)]]
    nv = len(ix) + 1
    equality = coo_matrix((eqvals, (eqrows, eqcols)), shape=(2*B+1+3*n, nv)).tocsc()
    rhs = np.zeros(2*B+1+3*n)
    rhs[2*B] = 1
    budget = 2 * (1-target) / 3
    # The last variable is a common lower bound on label masses. Maximizing
    # it improves conditioning while retaining the m=0 feasibility slice.
    uvals = np.r_[trace.ravel() - budget, -np.ones(len(ix)), np.ones(n)]
    urows = np.r_[li, n+li, n+np.arange(n)]
    ucols = np.r_[ix, ix, np.full(n, len(ix))]
    inequality = coo_matrix((uvals, (urows, ucols)), shape=(2*n, nv)).tocsc()
    objective = np.zeros(nv)
    objective[-1] = -1

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", category=OptimizeWarning, message="Unrecognized options.*")
        result = linprog(objective, A_ub=inequality, b_ub=np.zeros(2*n),
                         A_eq=equality, b_eq=rhs, bounds=(0, None), method="highs-ds",
                         options=dict(threads=1, primal_feasibility_tolerance=SOLVER_TOL,
                                      dual_feasibility_tolerance=SOLVER_TOL))
    out = dict(frame_id=frame_id, n=n, polar_count=len(polar), pair_count=len(pair),
               solver_status=int(result.status), solver_iterations=int(result.nit),
               accepted=False)
    if not result.success or result.x is None:
        out["solver_message"] = str(result.message)
        return out

    # Rebuild physical effects and compress them independently of the LP rows.
    x = result.x[:-1].reshape(B, 3, n)
    M = np.einsum("bci,bcj,bck->ijk", x, q, q.conj(), optimize=True)
    C = u.conj().transpose(0, 2, 1) @ M @ u
    masses = M.trace(axis1=1, axis2=2).real
    depths = C.trace(axis1=1, axis2=2).real
    conditional = masses > 1e-8
    eig = np.linalg.eigvalsh(C)
    column = x.sum(axis=2)
    residuals = dict(
        basis_balance_error=float(np.max(abs(column - column[:, [0]]))),
        mass_normalization_error=float(abs(column[:, 0].sum() - 1)),
        nonnegative_violation=float(max(0, -x.min())),
        povm_completeness_error=float(np.max(abs(M.sum(axis=0) - np.eye(3)))),
        unnormalized_zero_bias_error=float(np.max(abs(bias_entries(C)))),
        kernel_trace_violation=float(max(0, np.max(depths - budget*masses))),
        kernel_eigenvalue_violation=float(max(0, np.max(eig[:, 1] - budget*masses/2))),
    )
    direct_v = float(1 - 3 * np.max(eig[conditional, 1] / masses[conditional]))
    out.update(accepted=bool(max(residuals.values()) <= REPLAY_TOL and direct_v >= target - REPLAY_TOL),
               residuals=residuals, visibility_replayed_on_masses_above_1e_8=direct_v,
               active_label_count=int(conditional.sum()),
               smallest_active_label_mass=float(masses[conditional].min()),
               witness_nonzero_count=int(np.count_nonzero(x)),
               minimum_label_mass=float(masses.min()),
               basis_count_used=int(np.count_nonzero(column[:, 0] > 1e-8)))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, choices=(1, 2), default=2)
    parser.add_argument("--visibility", type=float, default=0.75001)
    args = parser.parse_args()
    tasks = [(f, args.visibility) for f in frames()]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(solve, tasks, chunksize=7))

    passed = [row for row in rows if row["accepted"]]
    residual_max = {
        name: max(row["residuals"][name] for row in rows if "residuals" in row)
        for name in next(row["residuals"] for row in rows if "residuals" in row)
    }
    weakest = min((row for row in rows if "residuals" in row),
                  key=lambda row: row["visibility_replayed_on_masses_above_1e_8"])
    report = dict(
        method="One SciPy/HiGHS LP per frame with exact zero-bias equations, maximizing the minimum label mass",
        threshold=args.visibility, solver_feasibility_tolerance=SOLVER_TOL,
        witness_replay_tolerance=REPLAY_TOL, frame_count=len(rows), feasible_count=len(passed),
        all_passed=len(passed) == len(rows), maximum_residuals=residual_max,
        weakest_witness_frame=weakest["frame_id"],
        minimum_visibility_replayed=weakest["visibility_replayed_on_masses_above_1e_8"],
        rows=rows,
    )
    dump(DATA / "zero_bias_075_sweep.json", report)
    print(f"{len(passed)}/{len(rows)} zero-bias LP witnesses replayed at {args.visibility:g}")
    print(f"Largest physical residual {max(residual_max.values()):.3g}")
    print(f"Weakest replay {report['minimum_visibility_replayed']:.12f} on {weakest['frame_id']}")
    if not report["all_passed"]:
        print("Failed:", [row["frame_id"] for row in rows if not row["accepted"]])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
