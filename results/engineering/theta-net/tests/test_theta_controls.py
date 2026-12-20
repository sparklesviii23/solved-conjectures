# (c) 2026 Vlad-Andrei Pomirleanu
"""Control changes must be isolated and measurements must reject invalid inputs."""

import numpy as np
import pytest
from patch_check import sample
from theta.origami import collapse
from theta.chirality import cost_difference
from theta.plaquette import extract
from theta.holonomy import screw_field
from funnel import pack, unpack
from evaluation import control, contact_table
from uncertainty import upper_tail
from inputs import read
from register import CRITERIA
from capcheck import interval


def test_background_control(device):
    o = device
    b, x, p, d0, d1, conf = o.convert(sample())
    full = collapse(o, b, x, p, d0, d1, conf, -5.30)
    empty = collapse(o, dict(b, cavity=False), x, p, d0, d1, conf, -5.30)
    assert np.array_equal(o.numpy(full[2][0]), o.numpy(empty[0]))
    assert np.all(o.numpy(empty[3]) == 0)
    assert o.numpy(full[1]).argmin() != 0


def test_threshold_and_suppression(device):
    o = device
    b, *_ = sample()
    field = np.zeros((24, 24), "f")
    tau = b["plaque"][2]
    field[b["active"]] = tau
    block = o.convert(b)
    take, _ = extract(o, o.array(field), block)
    assert not o.numpy(take).any()
    field[2, 18] = tau + 2
    field[2, 19] = tau + 1
    take, _ = extract(o, o.array(field), block)
    t = o.numpy(take)
    assert (t == 1.0).sum() == 4 and (t > 1.0).sum() == 0
    assert np.array_equal(t, t.T)


def test_offset_boundaries():
    z = np.zeros((32, 32))
    z[6, 25] = z[25, 6] = 1.0
    v = screw_field(z, (1.0,) * 6)
    assert np.allclose(v, v.T) and np.isclose(v.sum(), 2.0)
    assert v[6, 25] == 0 and v[5, 20] > 0 and v[2, 24] > 0
    z[:] = 0.0
    z[0, 30] = z[30, 0] = 1.0
    assert not screw_field(z, (1.0,) * 6).any()


@pytest.mark.parametrize("n", (11, 12, 13, 64, 131, 267))
def test_packed_register(n):
    v = np.triu(np.random.default_rng(n).integers(0, 2, (n, n)) > 0, 12)
    text = pack(v)
    assert np.array_equal(v, unpack(n, text))
    with pytest.raises(ValueError):
        unpack(n, text + "00")


def test_call_matched_control():
    t = np.zeros((14, 14), bool)
    t[0, 12] = t[0, 13] = True
    q = np.zeros_like(t)
    q[0, 12] = True
    m = control(q, t)
    assert m["hits"] == 1 and m["eligible"] == 3
    assert m["uniform_hits"] == pytest.approx(2 / 3)
    assert upper_tail([m, m]) == pytest.approx(4 / 9)
    assert contact_table([m])["uniform_f1"] == pytest.approx(4 / 9)
    assert contact_table([control(q * False, t)])["precision"] is None


def test_extreme_cap_certificate():
    z = interval()
    assert z["lower"] * 10**6 > 519843 * z["denominator"]
    assert z["upper"] * 10**6 < 519844 * z["denominator"]
    assert max(a for a, b in z["capped_rows"]) * 10**6 > 484204 * z["capped_denominator"]
    assert max(b for a, b in z["capped_rows"]) * 10**6 < 484205 * z["capped_denominator"]


def test_registered_parameter_budget():
    cfg = read(CRITERIA)
    assert cfg["params"] + sum(cfg["calibration_scalars"].values()) == cfg["total"]
    assert cfg["params_range"][0] <= cfg["params"] <= cfg["total"] <= cfg["params_range"][1]
    assert len(cfg["schedule"]) == 23


def test_resolved_orientation_vote(device):
    a = np.full(128, 0.25, dtype="f")
    b = a.copy()
    b[3] = np.nextafter(a[3], np.float32(1))
    target = np.full_like(a, 0.75)
    flags = np.ones_like(a)
    x, y, t, valid = device.convert((a, b, target, flags))
    delta = cost_difference(x, y, t, valid)
    expected = ((b.astype("d") - target) ** 2 - (a.astype("d") - target) ** 2).mean()
    assert expected < 0 and abs(delta.item() / expected - 1) < 2.0e-7
    assert cost_difference(y, x, t, valid).item() == -delta.item()
    flags[3] = 0.0
    assert cost_difference(x, y, t, device.array(flags)).item() == 0.0
