"""Numerical weighted triple exchange. Inputs c_i are effect traces, sum to three."""

from gate import *
from grid import grid
from time import perf_counter


def lift(r, basis, c, deg=1, d=1):
    P = r[:, :, None] * r[:, None, :].conj()
    M = np.zeros(((deg + 1) * 11 * (3 if d == 1 else 6) + 3 * (d + 1), 3, 4))
    a = 3 * np.array(c)
    u = a - 1
    for i, j, k in itertools.permutations(range(3)):
        A, B, C = P[i], P[j], P[k]
        x = np.trace(A @ B).real
        L = a[k] * C - (3 * I - a[i] * A - a[j] * B) / 7
        mat = [op * np.trace(f @ L).real for op in (I, B) for f in (I, A, B, A @ B)]
        mat.extend([L, B @ L, B @ A @ L])
        m = np.einsum("dab,fba->fd", basis[i], mat).real
        g = np.array(
            [1, u[i], u[j]]
            if d == 1
            else [1, u[i], u[j], u[i] ** 2, u[i] * u[j], u[j] ** 2]
        )
        M[: -3 * (d + 1), i] += np.einsum(
            "i,j,kl->ijkl", g, (2 * x - 1) ** np.arange(deg + 1), m
        ).reshape(-1, 4)
        R = a[j] * B - (3 * I - a[i] * A) / 8
        m2 = np.zeros((3, 4))
        m2[0, 0] = R.trace().real
        m2[1, 0] = np.trace(A @ R).real
        m2[2] = np.einsum("dab,ba->d", basis[i], R).real
        M[-3 * (d + 1) :, i] += np.einsum(
            "i,jk->ijk", u[i] ** np.arange(d + 1), m2
        ).reshape(-1, 4)
    return M.reshape(-1, 12)


def frames(rng, n, ct):
    for _ in range(ct):
        q = np.linalg.qr(rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3)))[0]
        if n < 9:
            q = np.vstack([q, np.zeros((9 - n, 3))])
        c = (abs(q) ** 2).sum(1)
        r = q / np.sqrt(np.maximum(c, 1e-10))[:, None]
        r[n:] = [1, 0, 0]
        yield r, c


def verify():
    rng = np.random.default_rng(42)
    for n in range(3, 10):
        r, c = next(frames(rng, n, 1))
        y = rng.normal(size=(9, 4))
        v = sum(
            lift(r[t], make(r[t])[1], c[t], 2, 2) @ y[t].ravel()
            for t in map(list, itertools.combinations(range(9), 3))
        )
        print(n, np.max(abs(v)))
        assert np.max(abs(v)) < 1e-10


def cases(rng, count):
    for i, r in enumerate(grid(rng, count)):
        yield r, np.ones(3) / 3
        for j in range(2):
            c = (
                rng.uniform(size=3)
                if j == 0
                else rng.choice([0.0, 0.2, 1 / 3, 0.55, 0.8], size=3)
            )
            yield r, c / max(1, np.linalg.eigvalsh(adj(r) @ (c[:, None] * r))[-1])


def run(v, count, deg, d):
    t = perf_counter()
    rng = np.random.default_rng(440)
    pool = []
    cuts = []
    data = []
    for r, c in cases(rng, count):
        s, b = make(r, alpha=(1 - v) / 3)
        sol = s.solve()
        if "Solved" not in str(sol.status):
            continue
        f = lift(r, b, c, deg, d)
        pool.append((r, c, s, f))
        cuts.append(f @ sol.x[:12])
        data.append((r, c, sol.x[:12]))
    print(len(pool), len(cuts[0]), flush=True)
    for it in range(25):
        res = linprog(
            np.r_[np.zeros(len(f)), -1],
            A_ub=np.c_[-np.array(cuts), np.ones(len(cuts))],
            b_ub=np.zeros(len(cuts)),
            bounds=(-1, 1),
        )
        if not res.success:
            raise RuntimeError(res.message)
        z = res.x[:-1]
        mu = -res.fun
        print(it, len(cuts), mu, round(perf_counter() - t, 1), end=" ", flush=True)
        w = -res.ineqlin.marginals
        ix = w > 1e-8
        np.savez(
            "lift_%g_%d_%d.npz" % (v, deg, d),
            r=np.array([x[0] for x in data])[ix],
            c=np.array([x[1] for x in data])[ix],
            y=np.array([x[2] for x in data])[ix],
            w=w[ix],
            z=z,
        )
        if mu < 1e-8:
            print("infeasible", ix.sum())
            break
        worst = 1000
        for r, c, s, f in pool:
            s.update(q=np.r_[z @ f, np.zeros(10)])
            a = s.solve()
            if "Solved" not in str(a.status):
                continue
            worst = min(worst, a.obj_val)
            if a.obj_val < mu * 0.95:
                cuts.append(f @ a.x[:12])
                data.append((r, c, a.x[:12]))
        print("min", worst, flush=True)
        if worst > 0:
            break


if __name__ == "__main__":
    if len(sys.argv) == 1:
        verify()
    else:
        run(float(sys.argv[1]), *map(int, sys.argv[2:]))
