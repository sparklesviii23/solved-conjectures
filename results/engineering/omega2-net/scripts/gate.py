# (c) 2026 Vlad-Andrei Pomirleanu
import sys, json
import numpy as np
from omega.runtime import setup
from omega2.operators import packets, scale, marginal, pivots, support


def witness():
    x = np.arange(16)
    u = np.full(16, 0.5)

    def channels(k):
        return np.where((x[:, None] < k) == (np.arange(8) < 4), 1.0, 0.001)

    return u, channels(8), channels(12)


def dense():
    u, d, a = witness()

    def packet(x):
        return np.lib.stride_tricks.sliding_window_view(
            np.pad(x * u[:, None], ((2, 2), (0, 0))), 5, axis=0
        )

    k = packet(d).reshape(16, -1) @ packet(a)[:, :, ::-1].reshape(16, -1).T
    c = np.ones(16)
    for _ in range(4):
        r = u / (1e-8 + k @ c)
        c = u / (1e-8 + k.T @ r)
    z = r[:, None] * k * c
    z = (z + z.T) / 2
    t = np.minimum(1, u / (z.sum(1) + 1e-8))
    return z, z * t[:, None] * t


def measure(engine):
    o = setup(engine)
    u, d, a = [o.array(x.astype(np.float32)) for x in witness()]
    packet = packets(o, u, d, a)
    data = {}
    for cap, ref in zip((False, True), dense()):
        x, y = scale(o, u, *packet, cap=cap)
        raw = o.numpy(x @ y.T)
        z = (raw + raw.T) / 2
        data["corrected" if cap else "literal"] = {
            "matrix": z.tolist(),
            "mass": o.numpy(marginal(o, x, y)).tolist(),
        }
    ids = {}
    for n in (16, 45, 52, 56, 57, 128):
        f = np.random.default_rng(n).standard_normal((n, 32)).astype("f")
        p = pivots(o, o.array(f), n)
        s = support(n, p, [(i, i + 1) for i in range(n - 1)])
        assert np.all(np.sort(s, axis=1)[:, 1:] > np.sort(s, axis=1)[:, :-1])
        assert s.shape == (n, min(n, 56))
        ids[str(n)] = p.tolist()
    data["pivots"] = ids
    return data


if __name__ == "__main__":
    d = measure(sys.argv[1])
    print(json.dumps(d, allow_nan=False))
