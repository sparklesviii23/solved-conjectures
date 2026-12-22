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
        self.offset = None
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
        if self.offset is not None:
            w = dict(w, offset=self.offset)
        return forward(self.o, w, b, self.prior, False, self.cfg, **flags)

    def update(self, b, y, lr, rate=None):
        o = self.o
        xp = o.xp

        def objective(w):
            if self.offset is not None:
                w = dict(w, offset=self.offset)
            out = forward(o, w, b, self.prior, True, self.cfg)
            if y is None:
                return (out["X"] ** 2).mean()
            return loss(o, b, out, y)

        val, g = xp.value_and_grad(objective)(self.unravel(self.w))
        gradient = flat(o, g)
        norm = xp.sqrt((gradient**2).sum())
        gradient = gradient / o.clip(norm + 1.0e-6, 1.0, 1.0e30)
        t = self.step + 1
        self.m = 0.90 * self.m + 0.1 * gradient
        self.v = 0.999 * self.v + 0.001 * gradient * gradient
        self.w = self.w - lr * (self.m / (1 - 0.90**t)) / (
            xp.sqrt(self.v / (1 - 0.999**t)) + 1.0e-8
        )
        amount = 1 - min(0.998, t / (t + 9)) if rate is None else rate
        self.ema = self.ema + amount * (self.w - self.ema)
        self.step = t
        xp.eval(self.w, self.m, self.v, self.ema, val, norm)
        o.finite(val, norm, self.w)
        return val
