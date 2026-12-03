"""Full qutrit matrix-marginal SDPs using Clarabel's real PSD cones."""
from itertools import combinations

import clarabel
import numpy as np
from scipy import sparse

TRIPLES = np.array(list(combinations(range(9), 3)))
TRIPLE_INDEX = {tuple(t): i for i, t in enumerate(TRIPLES)}
PARTITIONS = []
for t in TRIPLES:
    if t[0] != 0:
        continue
    complement = sorted(set(range(9)) - set(t))
    for pair in combinations(complement[1:], 2):
        u = (complement[0], *pair)
        v = tuple(sorted(set(complement) - set(u)))
        PARTITIONS.append(tuple(TRIPLE_INDEX[x] for x in (tuple(t), u, v)))
PARTITIONS = np.asarray(PARTITIONS)
INCIDENCE = sparse.coo_matrix(
    (np.ones(3 * len(PARTITIONS)),
     (PARTITIONS.ravel(), np.repeat(np.arange(len(PARTITIONS)), 3))),
    shape=(len(TRIPLES), len(PARTITIONS))
).tocsc()

BASIS = np.zeros((8, 3, 3), dtype=complex)
BASIS[0] = np.diag([1, -1, 0]) / np.sqrt(2)
BASIS[1] = np.diag([1, 1, -2]) / np.sqrt(6)
for k, (i, j) in enumerate(combinations(range(3), 2)):
    BASIS[2 + 2*k, i, j] = BASIS[2 + 2*k, j, i] = 1 / np.sqrt(2)
    BASIS[3 + 2*k, i, j] = 1j / np.sqrt(2)
    BASIS[3 + 2*k, j, i] = -1j / np.sqrt(2)

ROWS, COLS = np.tril_indices(6)
SCALE = np.where(ROWS == COLS, 1, np.sqrt(2))


def pack(h):
    realification = np.block([[h.real, -h.imag], [h.imag, h.real]])
    return realification[..., ROWS, COLS] * SCALE


def unpack_dual(values):
    realification = np.zeros((*values.shape[:-1], 6, 6))
    realification[..., ROWS, COLS] = values / SCALE
    realification[..., COLS, ROWS] = values / SCALE
    return (
        realification[..., :3, :3] + realification[..., 3:, 3:]
        + 1j * (realification[..., 3:, :3] - realification[..., :3, 3:])
    )


def projectors(rays):
    return rays[..., :, None] * rays[..., None, :].conj()


def marginals(rays, alpha=1):
    determinants = abs(np.linalg.det(rays[TRIPLES])) ** 2
    weights = np.prod(determinants[PARTITIONS], axis=1) ** alpha
    return INCIDENCE @ (weights / weights.sum())


def coordinates(matrices):
    return np.einsum("...ij,kji->...k", matrices, BASIS).real


def matrices(coordinates):
    return np.einsum("...k,kij->...ij", coordinates, BASIS)


class PartitionSDP:
    """Eliminate each block's third effect and all traces before solving."""

    def __init__(self, adaptive=False, tolerance=1e-7):
        self.adaptive = adaptive
        self.neq = 64 + adaptive
        self.n = 16 * len(TRIPLES) + adaptive * len(PARTITIONS) + 1
        self.ncone = 21 * 3 * len(TRIPLES)
        self.A = self._constraints()
        self.q = np.zeros(self.n)
        self.q[-1] = -1
        self.cones = (
            [clarabel.ZeroConeT(self.neq)]
            + ([clarabel.NonnegativeConeT(len(PARTITIONS))] if adaptive else [])
            + [clarabel.PSDTriangleConeT(6) for _ in range(3 * len(TRIPLES))]
        )
        self.settings = clarabel.DefaultSettings()
        self.settings.verbose = False
        self.settings.max_threads = 1
        self.settings.tol_gap_abs = tolerance
        self.settings.tol_gap_rel = tolerance
        self.settings.tol_feas = tolerance
        self.settings.chordal_decomposition_enable = False

    def _constraints(self):
        rows, cols, values = [], [], []

        def insert(row, col, value):
            r, c, v = np.broadcast_arrays(row, col, value)
            rows.extend(r.ravel())
            cols.extend(c.ravel())
            values.extend(v.ravel())

        components = np.arange(8)
        for t, labels in enumerate(TRIPLES):
            for a in range(2):
                for label, sign in ((labels[a], 1), (labels[2], -1)):
                    if label < 8:
                        insert(8 * label + components, 16*t + 8*a + components, sign)
        insert(np.arange(64), self.n - 1, 1)
        if self.adaptive:
            p = 16 * len(TRIPLES) + np.arange(len(PARTITIONS))
            insert(64, p, 1)
            insert(self.neq + np.arange(len(PARTITIONS)), p, -1)
        start = self.neq + self.adaptive * len(PARTITIONS)
        pack_basis = pack(BASIS).T
        identity = pack(np.eye(3)/3)
        for t in range(len(TRIPLES)):
            for a in range(3):
                psd_rows = start + 21 * (3*t + a) + np.arange(21)
                for b in range(2):
                    if a == b or a == 2:
                        sign = -1 if a == b else 1
                        insert(psd_rows[:, None], 16*t + 8*b + components, sign * pack_basis)
                if self.adaptive:
                    probabilities = INCIDENCE[t].nonzero()[1]
                    insert(psd_rows[:, None], 16 * len(TRIPLES) + probabilities,
                           -identity[:, None])
        return sparse.coo_matrix(
            (values, (rows, cols)), shape=(start + self.ncone, self.n)
        ).tocsc()

    def solve(self, rays, alpha=1, details=False):
        rays = np.asarray(rays)
        p = projectors(rays)
        if (
            rays.shape != (9, 3)
            or np.max(abs(np.trace(p, axis1=1, axis2=2) - 1)) > 2e-8
            or np.max(abs(p.sum(axis=0) - 3*np.eye(3))) > 2e-8
        ):
            raise ValueError("expected nine row-wise unit rays with sum_i P_i = 3 I")
        result = self._solve(p, None if self.adaptive else marginals(rays, alpha), details)
        return result

    def _solve(self, projectors, masses, details):
        self.A.data[-64:] = -coordinates(projectors[:8]).ravel()
        rhs = np.zeros(self.A.shape[0])
        if self.adaptive:
            rhs[64] = 1
        else:
            rhs[64:] = (
                np.repeat(masses, 3)[:, None] * pack(np.eye(3)/3)[None, :]
            ).ravel()
        A, b = self.A, rhs
        solver = clarabel.DefaultSolver(
            sparse.csc_matrix((self.n, self.n)), self.q, A, b,
            self.cones, self.settings
        )
        solution = solver.solve()
        if str(solution.status) not in {"Solved", "AlmostSolved"}:
            raise RuntimeError(f"Clarabel returned {solution.status}")
        result = {
            "v": solution.x[-1],
            "dual_v": -solution.obj_val_dual,
            "solve_time": solution.solve_time,
            "residuals": [solution.r_prim, solution.r_dual],
            "status": str(solution.status),
        }
        if details:
            x = np.asarray(solution.x)
            z = np.asarray(solution.z)
            if self.adaptive:
                result["probabilities"] = x[16 * len(TRIPLES):-1]
                masses = INCIDENCE @ result["probabilities"]
            effects = matrices(x[:16 * len(TRIPLES)].reshape(-1, 2, 8))
            effects = np.concatenate((effects, -effects.sum(axis=1, keepdims=True)), axis=1)
            witness = matrices(np.vstack((-z[:64].reshape(8, 8), np.zeros((1, 8)))))
            local = unpack_dual(z[-self.ncone:].reshape(-1, 3, 21))
            result.update(
                masses=masses,
                effects=effects + masses[:, None, None, None] * np.eye(3)/3,
                witness=witness,
                support=local[:, 2] + witness[TRIPLES[:, 2]],
                support_shifts=np.trace(local - local[:, 2:3], axis1=-2, axis2=-1).real/3,
            )
        return result


def dual_diagnostics(projectors, result):
    """Compute float diagnostics for the support-matrix dual certificate."""
    w = result["witness"]
    h = result["support"]
    d = result["support_shifts"]
    gaps = h[:, None] + d[:, :, None, None] * np.eye(3) - w[TRIPLES]
    epsilon = max(0, -np.linalg.eigvalsh(gaps).min())
    local_numbers = np.trace(h, axis1=-2, axis2=-1).real + d.sum(axis=1) + 3*epsilon
    rhs = np.einsum("aij,aji->", w, projectors).real
    return {
        "minimum_slack": -epsilon,
        "slope": rhs,
        "upper": result["masses"] @ local_numbers / rhs,
        "adaptive_upper": np.sum(local_numbers[PARTITIONS], axis=1).max() / rhs,
    }
