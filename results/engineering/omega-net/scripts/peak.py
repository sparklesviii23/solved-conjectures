"""Development-only memory breakdown. These barriers change the execution trace."""

import sys

import scaledata

import omega.flow as flow
import omega.model as model
from omega.runtime import setup
from omega.training import Trainer

o = setup("metal")
a = o.xp
n = int(sys.argv[1])
tr = Trainer(o, "A", 0)
b = tr.batch(scaledata.make(n))


def profile(module, name):
    f = getattr(module, name)

    def measured(*args, **kw):
        a.synchronize()
        a.reset_peak_memory()
        begin = a.get_active_memory()
        x = f(*args, **kw)
        if name == "support":
            a.eval(x.tri, x.reverse)
        elif name == "update":
            a.eval(x[0], x[1].tri, x[2])
        else:
            a.eval(x)
        a.synchronize()
        print(
            name,
            round(begin / 1e6),
            round(a.get_active_memory() / 1e6),
            round(a.get_peak_memory() / 1e6),
        )
        return x

    setattr(module, name, measured)


for k in ["transport", "support", "embed", "stack", "update", "decode_geometry"]:
    profile(model, k)
profile(flow, "context")
tr.predict(b)
