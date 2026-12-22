# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np

from omega.benchmark import diagnostics
from omega.config import Config
from omega.data import fixture, prepare, stream
from omega.dyadic import encode, exponent, reduce_sum
from omega.model import forward, initialize
from omega.parity import compare
from omega.scoring import score


def test_native_integer_controls(ops, rng):
    o = ops
    x = rng.normal(size=(11, 23, 9)).astype("f")
    e = int(np.frexp(np.max(abs(x)))[1])
    expected = np.trunc(np.ldexp(x.astype("d"), 30 - e)).astype("i8")
    a = o.array(x)
    code = encode(o, a, exponent(o, a))
    np.testing.assert_array_equal(o.numpy(code), expected)
    target = np.ldexp(expected.sum(1).astype("f"), e - 30)
    np.testing.assert_array_equal(o.numpy(reduce_sum(o, a, axis=1)), target)


def test_tiled_equivalence(ops):
    o = ops
    cfg = Config.small(chunk=11)
    b = o.convert(prepare(fixture(29), "A", cfg))
    w = o.convert(initialize(cfg))

    def run(flag):
        o.lean = flag
        try:
            r = forward(o, w, b, cfg)
            return {k: o.numpy(r[k]) for k in ("X", "initial", "d", "chi")}
        finally:
            o.lean = False

    a, bis = run(False), run(True)
    for k in a:
        np.testing.assert_allclose(a[k], bis[k], rtol=2e-5, atol=2e-5)


def test_lazy_input(ops):
    seen = []

    def rows():
        for i in [20, 21, 24]:
            seen.append(i)
            yield fixture(i, task="R2")

    lazy = stream(ops, rows(), "R2", Config())
    assert not seen
    a = next(lazy)
    assert a["layout"].n == 20 and seen == [20]
    assert next(lazy)["layout"].n == 21 and seen == [20, 21]


def test_reflection_audit(rng):
    x = rng.normal(size=(32, 3))
    ex = {"X": x}
    expected = score("R1", -x, ex)
    diagnostic = diagnostics("R1", -x, ex)
    assert expected["rmsd"] > 0.1
    assert expected["hits"] == expected["pairs"]
    assert diagnostic["orthogonal_rmsd"] < 1e-10
    assert diagnostic["reflected"]


def test_no_automatic_acceptance():
    ref = dict(g_x=np.zeros(2, dtype="f"), X=np.ones((4, 3), dtype="f"))
    assert compare(ref, ref)["pass_strict"]
    assert not compare(ref, ref | {"g_x": ref["g_x"] + 1e-12})["pass_strict"]
    assert not compare(ref, ref | {"X": ref["X"] + 1e-4})["pass_strict"]


def test_no_stale_hidden_info(ops):
    o = ops
    cfg = Config.small()
    w = o.convert(initialize(cfg))
    ex = fixture(24, task="R1")
    b = o.convert(prepare(ex, "R1", cfg))
    one = forward(o, w, b, cfg)["X"]
    forward(o, w, o.convert(prepare(fixture(20, task="R2"), "R2", cfg)), cfg)
    two = forward(o, w, b, cfg)["X"]
    np.testing.assert_array_equal(o.numpy(one), o.numpy(two))
