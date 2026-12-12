"""Fresh floating-point validation of the fixed fit, without retraining."""

from gate import features, make, sample, adj
from attack import params, rays
from scipy.optimize import minimize
import numpy as np
from itertools import combinations


def check_moments(rng):
    # Three independently rotated bases, and a frame with no orthogonal pairs.
    p = np.arange(9)
    frame = np.exp(
        2j * np.pi * p[:, None] * np.array([0, 1, 3])[None, :] / 9
    ) / np.sqrt(3)
    bases = np.vstack(
        [
            np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]
            for _ in range(3)
        ]
    )
    for r in (frame, bases):
        assert np.linalg.norm(adj(r) @ r - 3 * np.eye(3)) < 1e-12
        y = rng.normal(size=(9, 4))
        total = 0.0
        for t in map(list, combinations(range(9), 3)):
            _, B = make(r[t])
            assert np.max(abs(B @ r[t, None, :, None])) < 1e-12
            total += features(r[t], B) @ y[t].ravel()
        print("moment residual", abs(total).max())
        assert abs(total).max() < 1e-11


def test(z, v, seed=20261212):
    rng = np.random.default_rng(seed)
    statuses = {}

    def score(r):
        s, b = make(r, alpha=(1 - v) / 3, slack=True)
        f = features(r, b)
        s.update(q=np.r_[z @ f, np.zeros(10), 30.0])
        a = s.solve()
        status = str(a.status)
        statuses[status] = statuses.get(status, 0) + 1
        if status in ("Solved", "AlmostSolved"):
            return a.obj_val
        for penalty in (20.0, 10.0, 5.0):
            s.update(q=np.r_[z @ f, np.zeros(10), penalty])
            a = s.solve()
            status = str(a.status)
            statuses["retry " + status] = statuses.get("retry " + status, 0) + 1
            if status in ("Solved", "AlmostSolved"):
                return a.obj_val
        raise RuntimeError(status)

    cases = [(score(r), r) for r in sample(rng, 1500)]
    cases.sort(key=lambda t: t[0])
    print("v", v, "first 1500", statuses.copy(), "minimum", cases[0][0], flush=True)
    best = cases[0]
    starts = [r for _, r in cases[:3]] + [r for _, r in cases[3:500:75]]
    for r in starts:
        res = minimize(
            lambda x: score(rays(x)),
            params(r),
            method="Nelder-Mead",
            options={"maxiter": 110},
        )
        if res.fun < best[0]:
            best = res.fun, rays(res.x)
    r = best[1]
    print(
        "incl local refinement",
        statuses,
        "min",
        best[0],
        "overlaps",
        abs((r @ adj(r))[np.triu_indices(3, 1)]) ** 2,
        "D",
        abs(np.linalg.det(r)) ** 2,
        flush=True,
    )


if __name__ == "__main__":
    check_moments(np.random.default_rng(42))
    z = np.load("fit9.npy")
    for v in (0.75, 0.75025, 0.75125):
        test(z, v)
