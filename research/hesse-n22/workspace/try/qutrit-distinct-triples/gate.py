"""Numerical separation oracle for the distinct triple moment test."""

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import clarabel as cl
import itertools, sys

I = np.eye(3, dtype=complex)
H = [np.diag([1, -1, 0]), np.diag([1, 1, -2])]
for i, j in [(0, 1), (1, 2), (0, 2)]:
    A = np.outer(I[i], I[j])
    H.extend([A + A.T, 1j * (A - A.T)])
sigma = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def adj(x):
    return x.conj().swapaxes(-2, -1)


def psd(M):
    a, b = np.tril_indices(6)
    return (
        np.block([[M.real, -M.imag], [M.imag, M.real]])[:, a, b]
        * np.where(a == b, 1, np.sqrt(2))
    ).T


def make(r, alpha=1 / 12, binary=True, slack=False):
    # sum s_i=1, variables are three sets of 4 Bloch coefficients, Z traceless and two shifts
    v = np.linalg.svd(r[:, None, :].conj(), full_matrices=True)[2]
    V = adj(v)[:, :, 1:]
    basis = V[:, None] @ sigma @ adj(V)[:, None] / 2
    Y = np.zeros((3, 22, 3, 3), complex)
    T = np.eye(22)[0:12:4]
    for i in range(3):
        Y[i, i * 4 : i * 4 + 4] = basis[i]
    E = Y - alpha * T[:, :, None, None] * I
    E[:, 12:20] += H
    E[0, 20] = E[1, 21] = I
    E[2, 20:] = -I
    mats = [psd(e) for e in E]
    if binary:
        for i, j in itertools.permutations(range(3), 2):
            mats.append(
                psd(
                    Y[j]
                    - Y[i]
                    + ((1 - 2 * alpha) * T[i] - alpha * T[j])[:, None, None] * I
                )
            )
    blocks = np.vstack([T.sum(0), np.eye(22)[:12], *mats])
    cones = (
        [cl.ZeroConeT(1)]
        + [cl.SecondOrderConeT(4)] * 3
        + [cl.PSDTriangleConeT(6)] * len(mats)
    )
    b = np.zeros(len(blocks))
    b[0] = -1
    opts = cl.DefaultSettings()
    opts.verbose = False
    opts.max_threads = 1
    opts.chordal_decomposition_enable = False
    if slack:
        # Pay for relaxing every matrix constraint by delta I.
        blocks = np.column_stack(
            (blocks, np.r_[np.zeros(13), np.tile(psd(I[None])[:, 0], len(mats))])
        )
        blocks = np.vstack((blocks, np.eye(23)[-1]))
        b = np.r_[b, 0.0]
        cones.append(cl.NonnegativeConeT(1))
    m = blocks.shape[1]
    solver = cl.DefaultSolver(
        sparse.csc_matrix((m, m)),
        np.zeros(m),
        sparse.csc_matrix(-blocks),
        b,
        cones,
        opts,
    )
    return solver, basis


def features(r, basis, n=9, deg=2):
    P = r[:, :, None] * r[:, None, :].conj()
    M = np.zeros((deg + 1, 9, 3, 4))
    for i, j, k in itertools.permutations(range(3)):
        A, B, C = P[i], P[j], P[k]
        x = np.trace(A @ B).real
        L = C - (n * I / 3 - A - B) / (n - 2)
        mat = [op * np.trace(f @ L).real for op in (I, B) for f in (A, B, A @ B)]
        mat.extend([L, B @ L, B @ A @ L])
        M[:, :, i] += (2 * x - 1) ** np.arange(deg + 1)[:, None, None] * np.einsum(
            "dab,fba->fd", basis[i], mat
        ).real
    # row identities
    row = np.zeros((2, 3, 4))
    for i, j in itertools.permutations(range(3), 2):
        row[0, i, 0] += np.trace(P[i] @ P[j]).real - (n / 3 - 1) / (n - 1)
        row[1, i] += np.einsum("dab,ba->d", basis[i], P[j] - n * I / (3 * (n - 1))).real
    return np.vstack([M.reshape(-1, 12), row.reshape(2, 12)])


def sample(rng, count):
    for j in range(count):
        r = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        if j % 5 == 0:
            r = r.real + 0j
        if j % 5 == 1:
            r[:, 2] = 0
        if j % 5 == 2:
            a = rng.uniform(0, 1)
            t = rng.uniform(0, np.pi)
            G = np.array(
                [[1, a, a], [a, 1, a * np.exp(1j * t)], [a, a * np.exp(-1j * t), 1]]
            )
            e, u = np.linalg.eigh(G)
            if min(e) >= 0:
                r = u * np.sqrt(e)
        if j % 5 == 3:
            r[0] = [1, 0, 0]
            r[1, 0] = 0
            r[2, rng.integers(0, 3)] = 0
        yield r / np.linalg.norm(r, axis=1)[:, None]


def test(n, count, deg, binary):
    rng = np.random.default_rng(42)
    pool = []
    cuts = []
    data = []
    for j, r in enumerate(sample(rng, count)):
        s, b = make(r, binary=binary)
        sol = s.solve()
        if "Solved" not in str(sol.status):
            continue
        f = features(r, b, n, deg)
        pool.append((r, s, f))
        cuts.append(f @ sol.x[:12])
        data.append((r, sol.x[:12]))
    print("live triples", len(pool), flush=True)
    for it in range(30):
        res = linprog(
            np.r_[np.zeros(len(f)), -1],
            A_ub=np.c_[-np.array(cuts), np.ones(len(cuts))],
            b_ub=np.zeros(len(cuts)),
            bounds=(-1, 1),
        )
        z = res.x[:-1]
        mu = -res.fun
        print(it, len(cuts), mu, end=" ", flush=True)
        if mu < 1e-8:
            w = -res.ineqlin.marginals
            ix = w > 1e-8
            np.savez(
                "ghost%d.npz" % n,
                r=np.array([x[0] for x in data])[ix],
                y=np.array([x[1] for x in data])[ix],
                w=w[ix],
            )
            print("infeasible", ix.sum())
            break
        worst = 1000
        for r, s, f in pool:
            s.update(q=np.r_[z @ f, np.zeros(10)])
            a = s.solve()
            if "Solved" not in str(a.status):
                continue
            worst = min(worst, a.obj_val)
            if a.obj_val < mu * 0.95:
                cuts.append(f @ a.x[:12])
                data.append((r, a.x[:12]))
        print("min", worst, flush=True)
        if worst > 0:
            print(z)
            np.save("z%d" % n, z)
            break


if __name__ == "__main__":
    test(*map(int, sys.argv[1:]))
