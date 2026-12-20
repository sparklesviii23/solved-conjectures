# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent differential and word-by-word checks of the four shears."""

import numpy as np
from theta.trunk import initialize
from theta.config import Config
from theta.flow import taped, _vjp
from theta.streaming import terminal, step_state, pack_state, stream, shift


def error(a, b):
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ArithmeticError("Nonfinite derivative")
    if np.array_equal(a, b):
        return 0.0
    d = min(float(np.max(abs(a))), float(np.max(abs(b))))
    return float(np.max(abs(a - b))) / d if d else float("inf")


def changes(a, b):
    if a.dtype != b.dtype or a.shape != b.shape:
        raise ValueError("Packing")
    return int(
        np.unpackbits(
            np.frombuffer(a.tobytes(), np.uint8) ^ np.frombuffer(b.tobytes(), np.uint8)
        ).sum()
    )


def wrap_check(o):
    raw = np.array([-(2**63), 2**63 - 1, 0, 1, 77, -99], dtype=np.int64)
    step = np.array([-1, 11, -(2**63), 2**63 - 1, -77, 99], np.int64)
    h = shift(o, o.array(raw.copy()), o.array(step))
    d = changes(o.numpy(h).copy(), raw + step)
    r = shift(o, h, o.array(step), True)
    return d + changes(o.numpy(r), raw)


def test_stack(o, seed=12, n=137, m=9):
    cfg = Config()
    gen = np.random.default_rng(seed)
    w = initialize(seed, cfg)
    args = tuple(o.array(w[f"{key}{j}"]) for j in range(4) for key in ("a", "b", "w", "c"))
    z = gen.normal(size=(n, m, 2 * cfg.width)).astype("f") * 0.4
    z[-1, 0, 2] = 3.0
    z[-1, 0, -1] = -8.0
    x = o.array(z)
    v = o.array(gen.normal(size=(n, m, cfg.width)).astype("f") * 0.5)
    dz = o.array(gen.normal(size=z.shape).astype("f"))
    f = terminal(o, x, v, args, cfg)
    r = step_state(o, f, v, args, cfg, True)
    q = pack_state(o, x, cfg)
    mismatch = sum(changes(o.numpy(a), o.numpy(b)) for a, b in zip(r, q, strict=True))

    def probe(fn):
        y, g = _vjp(o, fn, (x, v, *args), dz)
        o.finite(y, g)
        return o.numpy(y).copy(), [o.numpy(t).copy() for t in g]

    y, g = probe(lambda a, b, *p: taped(o, a, b, p, cfg))
    measures = []
    for tile in [0, 64, 2048, 4096]:
        v2, adj = probe(lambda a, b, *p: stream(o, a, b, p, cfg, tile))
        measures.append(
            dict(
                tile_rows=tile,
                changed_bits=changes(y, v2),
                errors=[error(u, vv) for u, vv in zip(g, adj, strict=True)],
            )
        )
    return dict(
        word_errors=mismatch,
        wrap_errors=wrap_check(o),
        layers=4,
        retained_intermediate_states=0,
        comparisons=measures,
    )


if __name__ == "__main__":
    from pilots import begin

    begin()
    from omega.runtime import setup
    import sys

    d = test_stack(setup(sys.argv[1]))
    print(
        sys.argv[1],
        d["word_errors"],
        d["wrap_errors"],
        [(v["tile_rows"], v["changed_bits"], max(v["errors"])) for v in d["comparisons"]],
    )
