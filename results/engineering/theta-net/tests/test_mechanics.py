# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest
from hingecheck import measure
from sigma.origami import attenuate, distances, long_spring, phase_energy
from sigma.model import stress_projection
from sigma.capacity import total
from capcheck import dense, measure as certificate
from verify_sigma import verify_matrix


@pytest.mark.parametrize("case", ["joint", "impossible", "single"])
def test_hinges(device, case):
    r = measure(device, case)
    assert r["initial"] > 16.0 and r["distortion"] < 0.15
    assert min(r["false_range"]) > 16.0 and r["selected"]
    if case == "impossible":
        assert r["index"] == 0 and min(r["energy"][1:]) > r["energy"][0]
    else:
        assert r["index"] == 1 and r["final"] < 7.0
        if case == "joint":
            assert r["source"] == [1, 2] and min(r["energy"][2:]) > r["energy"][1]


def test_short_range_and_cavity(device):
    o = device
    r = o.array(np.array([2.0, 3.0, 5.0, 12.0, 16.0, 30.0], "f"))
    candidate = r > 0.0
    local = r < 0.0
    attenuation = attenuate(o, r, r * 0 + 22.0, candidate, r * 0 + 1, candidate)
    spring = long_spring(o, r, r * 0 + 22.0, attenuation, local, r * 0, 0.01, candidate)
    assert np.max(o.numpy(attenuation)[:-1]) < 0.02 and o.numpy(attenuation)[-1] == 1.0
    assert np.min(o.numpy(spring)[:2]) > 0.1
    assert np.min(o.numpy(spring)[2:5]) > 0.0 and o.numpy(spring)[-1] < 0.0


def test_mixture_limits(device):
    o = device

    def cost(p, d):
        v = o.array(np.array([p, d, 5.45, 22.0], "f"))
        return float(o.numpy(phase_energy(o, v[1], v[0], v[2], v[3])))

    assert cost(0.995, 5.45) < cost(0.995, 22.0) and cost(0.001, 5.45) > cost(0.001, 22.0)
    assert all(np.isfinite(cost(p, 5000.0)) for p in (1.0e-6, 0.999999))


def test_dilation(device):
    o = device
    rng = np.random.default_rng(126)
    v = o.array(rng.standard_normal((4, 28, 3)).astype("f"))
    d = distances(o, o.array(rng.standard_normal((28, 10)).astype("f"))) * (1 - o.eye(28))
    x, energy, states = stress_projection(o, v, d, d)
    u = distances(o, states) * (1 - o.eye(28))
    eq = (u * (u - d)).sum(-1).sum(-1) / (u * u).sum(-1).sum(-1)
    assert abs(o.numpy(eq)).max() < 1.0e-6
    assert np.array_equal(o.numpy(x), o.numpy(states)[o.numpy(energy).argmin()])


def test_capacity(device):
    name = "cpu" if device.is_torch else ("metal" if device.device == "metal" else "mlx")
    report = certificate(name)
    raw, cap = dense()
    _, low = verify_matrix(report["literal"], raw)
    err, high = verify_matrix(report["corrected"], cap)
    assert low > 0.5198 and high <= 0.5 and err < 1.0e-6


def test_readout_exponents(device):
    o = device
    for power in (-149, -126, -99, -10, 0, 50, 100):
        v = np.ldexp(np.array([1.0, -2.0, 4.0, 8.0, -3.0, -4.0], np.float32), power)
        x = o.array(np.tile(v[None, :, None], (5, 1, 16)))
        y = o.numpy(total(o, x, 1))
        assert np.all(y == np.float32(np.ldexp(4.0, power)))


def test_contact_schur_extension(device):
    from hingecheck import hinged, GOOD, BAD
    from sigma.origami import contact_map

    b, x, p, d, e, _ = hinged("joint")
    rank = np.zeros_like(d, dtype="f")
    for band, (i, j) in enumerate((GOOD, BAD, (5, 17)), 1):
        rank[i, j] = rank[j, i] = band
    o = device
    a, z, r = contact_map(o, o.convert(b["wood"]), o.array(rank), o.array(e.astype("f")))
    a, z, r = map(o.numpy, (a, z, r))
    base, u, c, *_ = b["wood"]
    inverse = base - u @ c
    system = np.linalg.inv(inverse.astype("d"))
    for m in range(4):
        assert np.all(a[m, :, m:] == 0)
        ref = np.linalg.solve(system + a[m] @ a[m].T / 0.042, a[m] / 0.042)
        assert np.max(abs(ref - z[m])) < 2.0e-6
    assert np.max(abs(r - 5.45)) < 1.0e-6


def test_readout_adjoint(device):
    from sigma.trunk import readout

    o = device
    rng = np.random.default_rng(42)
    raw = rng.normal(size=(8, 31, 16)).astype("f")
    valid = rng.random((8, 31)) > 0.3
    x = o.array(raw)

    def f(t):
        return readout(o, t, o.array(valid)).sum()

    if o.is_torch:
        x.requires_grad_(True)
        g = o.xp.autograd.grad(f(x), x)[0]
    else:
        g = o.xp.grad(f)(x)
    ref = (valid / valid.sum(1, keepdims=True))[..., None]
    assert np.max(abs(o.numpy(g) - ref)) < 1.0e-7
