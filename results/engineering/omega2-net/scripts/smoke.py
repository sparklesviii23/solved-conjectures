# (c) 2026 Vlad-Andrei Pomirleanu
import sys
from omega.runtime import setup
from omega.data import fixture
from omega2.model import initialize, preprocess, forward

o = setup(sys.argv[1])
w = o.convert(initialize())
b = preprocess(o, fixture(45))


def objective(w):
    result = forward(o, w, b, -2.0, True)
    return (result["X"] ** 2).mean() + result["E"].mean()


if o.is_torch:
    for x in w.values():
        x.requires_grad_(True)
    y = objective(w)
    y.backward()
    g = {k: x.grad for k, x in w.items()}
else:
    y, g = o.xp.value_and_grad(objective)(w)
o.finite(y, g)
print(o.numpy(y), len(g), o.numpy(g["readout"]).max())
