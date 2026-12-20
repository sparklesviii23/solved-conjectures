# (c) 2026 Vlad-Andrei Pomirleanu
import json
import numpy as np
from omega.runtime import load, setup
from omega2.model import initialize, preprocess, forward
from omega2.loss import loss, prior

o = setup("metal")
xp = o.xp
train = load("A")["train"]
bias = prior(train)
rng = np.random.default_rng(413)
w = o.convert(initialize(0))
m = {k: v * 0 for k, v in w.items()}
v = {k: x * 0 for k, x in w.items()}
rows = []
ema = dict(w)
for step, index in enumerate(rng.permutation(len(train))[:128], 1):
    ex = train[index]
    b = preprocess(o, ex)
    y = o.array(ex["X"])

    def fn(params):
        return loss(o, b, forward(o, params, b, bias, True), y)

    val, g = xp.value_and_grad(fn)(w)
    for k in w:
        m[k] = 0.9 * m[k] + 0.1 * g[k]
        v[k] = 0.999 * v[k] + 0.001 * g[k] ** 2
        w[k] = w[k] - 0.0002 * (m[k] / (1 - 0.9**step)) / (
            xp.sqrt(v[k] / (1 - 0.999**step)) + 1e-8
        )
    ema = {k: 0.99 * ema[k] + 0.01 * w[k] for k in w}
    xp.eval(w, m, v, val, ema)
    rows.append([int(index), float(val.item())])
    if step % 16 == 0:
        print(step, np.mean([x[1] for x in rows[-16:]]), flush=True)
w = ema
o.finite(w)
np.savez("results/fitted.npz", **{k: o.numpy(x) for k, x in w.items()})
json.dump(rows, open("results/fit.json", "w"), allow_nan=False)
