# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest

from omega.guards import install
from omega.ops import Ops


def pytest_addoption(parser):
    parser.addoption("--engine", choices=["cpu", "metal", "mlx", "cuda"], default="cpu")


@pytest.fixture(scope="session")
def ops(request):
    install()
    device = request.config.getoption("--engine")
    if device in ("metal", "mlx"):
        return Ops("mlx", "cpu" if device == "mlx" else device)
    o = Ops("torch", device)
    o.xp.set_num_threads(2)
    o.xp.set_float32_matmul_precision("highest")
    o.xp.use_deterministic_algorithms(True)
    return o


@pytest.fixture
def rng():
    return np.random.default_rng(42)


@pytest.fixture
def grad(ops):
    def compute(fn, *xs):
        vs = [ops.array(x) for x in xs]
        if ops.is_torch:
            for v in vs:
                v.requires_grad_(True)
            f = fn(*vs)
            gs = ops.xp.autograd.grad(f, vs)
        else:
            f, gs = ops.xp.value_and_grad(fn, argnums=list(range(len(xs))))(*vs)
            if not isinstance(gs, (tuple, list)):
                gs = [gs]
        ops.finite(f, gs)
        return ops.numpy(f), [ops.numpy(g) for g in gs]

    return compute
