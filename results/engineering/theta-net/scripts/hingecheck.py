# (c) 2026 Vlad-Andrei Pomirleanu
"""Two fixed-base screw cylinders. The second constraint has a rigid distance."""

import numpy as np
from scipy.spatial.distance import cdist
from omega.runtime import setup
from sigma.origami import collapse
from sigma.priors import preconditioner, screw

GOOD = (6, 20)
BAD = (0, 12)


def hinged(kind):
    q = screw(7)
    body = np.vstack((q[:, 0], q[::-1, 1]))
    body -= body[0]
    axis = body[6] / np.linalg.norm(body[6])
    radial = -body[3] + axis * (body[3] @ axis)
    radial /= np.linalg.norm(radial)
    first = body @ np.stack((radial, axis, np.cross(radial, axis)), 1)
    x = np.vstack((first, first * [-1, 1, -1] + [24.0, 0.0, 0.0]))
    n = len(x)
    p = np.full((n, n), 0.005)
    active = np.zeros((n, n), bool)
    score = np.zeros((n, n))
    for k, (i, j) in enumerate({"joint": [GOOD, BAD], "impossible": [BAD], "single": [GOOD]}[kind]):
        p[i, j] = p[j, i] = 0.16 if (i, j) == GOOD else 0.04
        score[i, j] = score[j, i] = 1.0 if (i, j) == GOOD else 0.12
        active[i, j] = active[j, i] = True
    roots = np.eye(n)[[0, 14]]
    owner = np.repeat(np.eye(2), 14, axis=1)
    chain = (np.arange(n - 1) % 7 != 6).astype(int)
    bond = np.diag(chain, 1).astype(bool)
    local = np.zeros((n, n))
    edges = [(a + i, a + 13 - i) for a in (0, 14) for i in range(7)]
    for i, j in edges:
        local[i, j] = local[j, i] = 1.0
    b = dict(
        active=active,
        cavity=True,
        score=score,
        body=(roots, owner, np.ones(n)),
        bond=bond | bond.T,
        local=local,
        exposure=np.ones((n, n)),
        eligible=active,
        wood=preconditioner(n, chain, edges, 1.8, 4.0),
    )
    return b, x, p, cdist(x, x), np.full((n, n), 5.45), np.ones((n, n))


def measure(o, case):
    b, x, p, d0, d1, conf = hinged(case)
    b["body"] = tuple(q.astype("f") for q in b["body"])
    b["score"] = b["score"].astype("f")
    b["local"] = b["local"].astype("f")
    b["exposure"] = b["exposure"].astype("f")
    values = o.convert((b, *(q.astype("f") for q in (x, p, d0, d1, conf))))
    y, en, z, order = collapse(o, *values, -5.30)
    y, en, z, order = [o.numpy(v) for v in (y, en, z, order)]
    best = int(np.argmin(en))
    mask = np.kron(np.eye(2), np.ones((14, 14))).astype(bool)
    return dict(
        case=case,
        energy=en.tolist(),
        index=best,
        initial=float(d0[GOOD]),
        final=float(np.linalg.norm(y[GOOD[0]] - y[GOOD[1]])),
        impossible=float(d0[BAD]),
        false_range=[float(np.linalg.norm(u[BAD[0]] - u[BAD[1]])) for u in z],
        distortion=max(float(abs(cdist(u, u) - d0)[mask].max()) for u in z),
        source=[int(order[GOOD]), int(order[BAD])],
        selected=bool(np.array_equal(z[best], y)),
        points=z.tolist(),
        initial_points=x.tolist(),
    )


if __name__ == "__main__":
    import sys

    o = setup(sys.argv[1])
    for case in ("joint", "impossible", "single"):
        result = measure(o, case)
        print({k: v for k, v in result.items() if "points" not in k})
