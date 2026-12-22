# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from sigma.conditioning import descriptors, sufficient, estimate, SIZE
from sigma.observations import prepare
from sigma.ribbon import propose
from inputs import dataset


def test_support_covariates():
    for e in dataset("R1")["train"][:3]:
        b = prepare(e, "R1")
        features, lookup = b["conditional"]
        assert features.shape == (int(b["active"].sum()) // 2 + 1, SIZE)
        assert np.all(lookup == lookup.T) and np.array_equal(lookup > 0, b["active"])
        assert (features[0] == 0).all() and (features[1:, -1] == 1).all()
        assert np.array_equal(lookup[np.triu(lookup > 0)], np.arange(1, len(features)))
        altered = dict(e, X=np.full_like(e["X"], np.nan))
        c = prepare(altered, "R1")
        assert all(
            np.array_equal(x, y) for x, y in zip(c["conditional"], b["conditional"], strict=True)
        )


def test_prior_finite_and_replication():
    rng = np.random.default_rng(413)
    x = rng.normal(size=(240, SIZE)).astype("f")
    x[:, -1] = 1.0
    y = x[:, 2] + rng.normal(size=len(x)) > 1.0
    samples = [("one", x, y)]
    delta = estimate(samples, -1.0)
    assert np.isfinite(delta).all() and delta[2] > 0
    assert np.allclose(delta, estimate(samples * 3, -1.0), rtol=1.0e-6, atol=1.0e-6)
    assert np.all(estimate([("one", x, y & False)], -0.2) == 0)
    assert np.all(estimate([("one", x[:0], y[:0])], -0.2) == 0)


def test_conditional_zero_support():
    n = 48
    v = propose(np.zeros(n, np.int32))
    active = np.zeros((n, n), bool)
    features, index = descriptors(v, active, np.zeros((n, 3)), np.zeros((n, n)))
    assert not np.any(features) and not np.any(index)
    e = dataset("R1")["train"][0]
    b = prepare(e, "R1")
    x, y = sufficient(b, e["X"])
    assert len(x) == len(y) and y.dtype == np.bool_
