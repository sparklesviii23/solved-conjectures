# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized Adam updates, with one first and one second moment per scalar."""

import math
from .model import initialize, forward, count
from .loss import loss
from .config import Config


def flat(o, w):
    return o.cat([v.reshape(-1) for v in w.values()], 0)


class Solver:
    def __init__(self, o, prior, seed, cfg=Config()):
        self.o = o
        self.prior = prior
        self.cfg = cfg
        weights = initialize(seed, cfg)
        self.sizes = {k: v.shape for k, v in weights.items()}
        self.params = count(weights)
        self.w = flat(o, o.convert(weights))
        self.ema = self.w
        self.step = 0
        self.compiled = {}
        self.m = self.w * 0
        self.v = self.w * 0
        o.sync(self.w, self.m, self.v)

    def unravel(self, vector):
        start = 0
        weights = {}
        for k, shape in self.sizes.items():
            stop = start + math.prod(shape)
            weights[k] = vector[start:stop].reshape(shape)
            start = stop
        if start != len(vector):
            raise ValueError("Parameter extent")
        return weights

    def predict(self, b, weights=None, **flags):
        w = self.unravel(self.ema if weights is None else weights)
        if self.o.device=="metal" and b["layout"].n>4096 and not flags:
            from .geometry_rows import inference
            return inference(self.o,w,b,self.prior,self.cfg)
        return forward(self.o, w, b, self.prior, False, self.cfg, **flags)

    def compiled_step(self,b,y):
        """Cache an FP32 training graph by task and shape. All observations are arguments."""
        o = self.o
        xp = o.xp
        meta = {k:v for k,v in b.items() if not isinstance(v,(xp.array,tuple))}
        arrays = {k:v for k,v in b.items() if k not in meta}
        key = (tuple(meta.items()),self.prior,self.cfg)
        if key not in self.compiled:
            prior,cfg = self.prior,self.cfg
            def objective(w,obs,target):
                sample = dict(meta,**obs)
                out = forward(o,w,sample,prior,True,cfg)
                return loss(o,sample,out,target)
            self.compiled[key] = xp.compile(xp.value_and_grad(objective))
        return self.compiled[key](self.unravel(self.w), arrays, y)

    def update(self, b, y, lr, rate=None):
        o = self.o
        xp = o.xp
        lr = float(lr)
        if rate is not None:
            rate = float(rate)

        def objective(w):
            out = forward(o, w, b, self.prior, True, self.cfg)
            if y is None:
                return (out["X"] ** 2).mean()
            return loss(o, b, out, y, self.cfg.tile_rows)

        if b["layout"].folded and b["layout"].n > 4096:
            from .streaming import value_grad
            val, g = value_grad(o, b, self.unravel(self.w), y, self.prior, self.cfg)
        elif (self.cfg.compiled and o.device=="metal" and y is not None
              and b["task"] in ("A","D","R2") and b["layout"].n<=512):
            val,g = self.compiled_step(b,y)
        else:
            val, g = xp.value_and_grad(objective)(self.unravel(self.w))
        gradient = flat(o, g)
        norm = xp.sqrt((gradient**2).sum())
        gradient = gradient / o.clip(norm + 1.0e-6, 1.0, 1.0e30)
        t = self.step + 1
        self.m = 0.90 * self.m + 0.1 * gradient
        self.v = 0.999 * self.v + 0.001 * gradient * gradient
        decay = self.cfg.decay if b["task"]=="A" else 0.
        self.w = (1.-lr*decay)*self.w - lr * (self.m / (1 - 0.90**t)) / (
            xp.sqrt(self.v / (1 - 0.999**t)) + 1.0e-8
        )
        amount = 1 - min(0.998, t / (t + 9)) if rate is None else rate
        self.ema = self.ema + amount * (self.w - self.ema)
        self.step = t
        xp.eval(self.w, self.m, self.v, self.ema, val, norm)
        o.finite(val, norm, self.w)
        return val
