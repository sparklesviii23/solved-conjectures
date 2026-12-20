"""Checks for the independent range study."""

import math

import numpy as np
import pytest
from omega.range_response import collect_dense, contract


def test_obstruction():
    gaps = np.arange(12, 65537, dtype=float)
    arc = 6 * gaps / np.sqrt(1 + 0.12 * (gaps - 1) + ((gaps - 1) / 6) ** 2)
    assert np.all(np.diff(arc) > 0)
    shortest = 0.35 * arc + 0.65 * 10 * np.sqrt(2)
    assert min(shortest) * (math.sqrt(1 + 0.88**2) - 0.88) > 8


def test_metric_domain(ops, grad):
    o = ops
    residual = np.array([-5.0, -2.0, -1.0, -0.01, 0.0, 0.01, 1.0, 2.0, 5.0], np.float32)
    scale = np.array([40.0, 40.0, 40.0, 40.0, 40.0, 40.0, 40.0, 40.0, 40.0], np.float32)

    def response(z):
        prior = o.array(scale)
        gap = o.array(np.full(z.shape, 13, np.float32))
        a = 0.88 * o.xp.tanh(z)
        base = prior * (o.xp.sqrt(1 + a * a) + a)
        return contract(o, gap, z, 0.88, prior, base, gap > 0)

    y = o.numpy(response(o.array(residual)))
    expected = 0.88 * np.tanh(residual.astype(float))
    pred = scale * np.where(
        residual < 0, np.exp(0.88 * residual), np.sqrt(1 + expected**2) + expected
    )
    np.testing.assert_allclose(y, pred, rtol=3e-6)
    assert all(np.diff(y) > 0) and y[1] < 8 < y[2]
    _, (g,) = grad(lambda z: response(z).sum(), residual)
    truth = np.where(
        residual < 0,
        0.88 * pred,
        scale
        * 0.88
        * (1 - np.tanh(residual.astype(float)) ** 2)
        * (1 + expected / np.sqrt(1 + expected**2)),
    )
    np.testing.assert_allclose(g, truth, rtol=7e-4, atol=2e-5)


def test_no_change_to_other_entries(ops):
    o = ops
    gap = o.array(np.array([3, 5, 11, 12, 16, 30, 30], np.float32))
    raw = o.array(np.array([-3, -2, -1, -1, 0, 1, -1], np.float32))
    prior = o.array(np.full((7,), 30, np.float32))
    allowed = o.ids(7) != 6
    base = o.array(np.array([2, 4, 9, 10, 30, 60, 0], np.float32))
    y = o.numpy(contract(o, gap, raw, 0.88, prior, base, allowed))
    assert np.array_equal(y[[0, 1, 2, 4, 5, 6]], np.array([2, 4, 9, 30, 60, 0]))
    assert y[3] == pytest.approx(30 * math.exp(-0.88), rel=4e-6)


def test_unordered_measurement():
    n = 21
    idx = np.broadcast_to(np.arange(n), (n, n)).copy()
    keep = np.zeros_like(idx, dtype=bool)
    keep[0, 12] = keep[12, 0] = keep[0, 11] = keep[1, 18] = True
    a = np.zeros_like(idx, float)
    a[0, 12] = 4
    a[12, 0] = 6
    a[1, 18] = 8
    mask, out = collect_dense(n, idx, keep, a)
    assert mask.sum() == 2 and out[0, 12] == 5 and out[1, 18] == 8 and not mask[0, 11]


def test_reachable_for_all_measured_orders(ops):
    o = ops
    p = np.geomspace(19, 192, 50).astype(np.float32)
    z = (np.log(6 / p) / 0.88).astype(np.float32)
    gap = o.array(np.full_like(p, 12))
    d = contract(o, gap, o.array(z), 0.88, o.array(p), o.array(p), gap > 0)
    np.testing.assert_allclose(o.numpy(d), np.full(len(p), 6), atol=6e-6)
