from gate import *
from scipy.optimize import minimize


def rays(x):
    a, b, c, t = x
    return np.array(
        [
            [1, 0, 0],
            [np.cos(a), np.sin(a), 0],
            [np.cos(b), np.sin(b) * np.cos(c) * np.exp(1j * t), np.sin(b) * np.sin(c)],
        ]
    )


def params(r):
    r = r.copy()
    r *= np.exp(-1j * np.angle(r @ r[0].conj()))[:, None]
    a, b = np.arccos(np.clip(abs(r[1:] @ r[0].conj()), 0, 1))
    w = (r[2] @ r[1].conj() - np.cos(a) * np.cos(b)) / (np.sin(a) * np.sin(b) + 1e-14)
    return np.array([a, b, np.arccos(min(abs(w), 1)), np.angle(w)])


def oracle(x, z, n):
    r = rays(x)
    s, b = make(r)
    f = features(r, b, n, (len(z) - 2) // 9 - 1)
    s.update(q=np.r_[z @ f, np.zeros(10)])
    a = s.solve()
    if "Solved" not in str(a.status):
        return 10.0
    return a.obj_val


def search(z, n, steps):
    rng = np.random.default_rng(433)
    seeds = [params(r) for r in sample(rng, steps)]
    vals = np.array([oracle(x, z, n) for x in seeds])
    out = []
    for i in np.argsort(vals)[:10]:
        res = minimize(
            oracle,
            seeds[i],
            args=(z, n),
            method="Nelder-Mead",
            options={"maxiter": 110, "xatol": 1e-5},
        )
        r = rays(res.x)
        out.append(r)
        print(
            round(vals[i], 6),
            round(res.fun, 7),
            (abs((r @ adj(r))[np.triu_indices(3, 1)]) ** 2).round(5),
            round(abs(np.linalg.det(r)) ** 2, 6),
            flush=True,
        )
    return out


if __name__ == "__main__":
    n = int(sys.argv[1])
    np.save("adv%d" % n, search(np.load("z%d.npy" % n), n, 500))
