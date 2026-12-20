# (c) 2026 Vlad-Andrei Pomirleanu
import sys, json, numpy as np
from compare import capture
from omega.runtime import setup
from omega.data import fixture
from omega2.model import initialize, preprocess, forward
from omega.parity import compare


def check(engine):
    o = setup(engine)
    w = initialize()
    rows = {}
    for n in (20, 45, 57, 81):
        ex = fixture(n, seed=12)
        y = np.random.default_rng(n).standard_normal((n, 3)).astype("f")
        ex["X"] = y
        a = preprocess(o, ex, pad=False)
        ex["X"] = y[::-1].copy() * 100
        b = preprocess(o, ex, pad=False)

        def same(x, y):
            if isinstance(x, tuple):
                return all(same(v, t) for v, t in zip(x, y))
            if isinstance(x, str):
                return x == y
            return o.numpy(x).tobytes() == o.numpy(y).tobytes()

        assert all(same(a[k], b[k]) for k in a)

        def predict(data):
            return forward(o, o.convert(w), data, -2.0, False)

        first = predict(a)
        second = predict(b)
        assert all(same(first[k], second[k]) for k in first)
        pad = preprocess(o, ex, pad=True)
        ref = capture(o, b, w, o.array(y), -2.0)
        test = capture(
            o, pad, w, o.array(np.pad(y, ((0, len(pad["raw"]) - n), (0, 0)))), -2.0
        )
        for k in (
            "P",
            "seed",
            "chi",
            "capacity",
            "X",
            "d0",
            "d1",
            "index",
            "mask",
            "scores",
        ):
            test[k] = test[k][:n]
        test["distances"] = test["distances"][:n, :n]
        report = compare(ref, test)
        errors = report["outputs"] | report["gradients"]
        rows[n] = dict(
            absolute={k: float(np.max(np.abs(test[k] - ref[k]))) for k in ref},
            maximum=max(errors.values()),
            worst=max(errors, key=errors.get),
            scramble=True,
            errors=errors,
        )
    return rows


if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1]), allow_nan=False))
