# (c) 2026 Vlad-Andrei Pomirleanu
import sys
import numpy as np
from omega.runtime import setup
from omega.data import fixture
from omega2.model import initialize, preprocess, forward

o = setup("mlx")
n = 45
w = o.convert(initialize())


def extract(pad):
    b = preprocess(o, fixture(n, seed=12), pad=pad)
    data = {}

    def trace(frame, event, arg):
        if event == "return" and frame.f_code == forward.__code__:
            for k, x in frame.f_locals.items():
                if hasattr(x, "shape") and len(x.shape) > 0 and x.shape[0] >= n:
                    data[k] = o.numpy(x[:n]).astype("d")
        return trace

    sys.settrace(trace)
    forward(o, w, b, -2.0, True)
    sys.settrace(None)
    return data


a, b = extract(False), extract(True)
for k in a:
    diff = abs(a[k] - b[k])
    if diff.max():
        print(k, diff.max(), np.count_nonzero(diff))
