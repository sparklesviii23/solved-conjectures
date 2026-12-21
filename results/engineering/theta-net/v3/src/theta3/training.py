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

        if (self.cfg.compiled and o.device=="metal" and y is not None
              and b["task"] in ("A","D","R2") and b["layout"].n<=512):
            val,g = self.compiled_step(b,y)
        else:
            val, g = xp.value_and_grad(objective)(self.unravel(self.w))
        return self.optimize(flat(o,g),val,lr,rate,b["task"])

    def optimize(self,gradient,val,lr,rate,task):
        o=self.o
        xp=o.xp
        norm = xp.sqrt((gradient**2).sum())
        gradient = gradient / o.clip(norm + 1.0e-6, 1.0, 1.0e30)
        t = self.step + 1
        self.m = 0.90 * self.m + 0.1 * gradient
        self.v = 0.999 * self.v + 0.001 * gradient * gradient
        decay = self.cfg.decay if task=="A" else 0.
        self.w = (1.-lr*decay)*self.w - lr * (self.m / (1 - 0.90**t)) / (
            xp.sqrt(self.v / (1 - 0.999**t)) + 1.0e-8
        )
        amount = 1 - min(0.998, t / (t + 9)) if rate is None else rate
        self.ema = self.ema + amount * (self.w - self.ema)
        self.step = t
        if t%100==0:
            self.teleport()
        o.sync(self.w, self.m, self.v, self.ema, val, norm)
        o.finite(val, norm, self.w)
        return val

    def teleport(self):
        # The two factors meet without a bias or an intervening nonlinearity.
        # Scale a column and the corresponding row by reciprocal powers of two.
        o=self.o
        xp=o.xp
        phi=self.unravel(self.w)
        g=phi["gauge"]
        col=(phi["metric_in"]**2).sum(0)
        row=(g**2).sum(1)
        ex=xp.round(.25*xp.log2((col+1.e-12)/(row+1.e-12)))
        phase=(self.step//100)%2
        desired=xp.where((o.ids(64)+phase)%2==0,1.,-1.)
        c=2.**o.clip(ex+desired,-2.,2.)
        def move(vector,power):
            weights=self.unravel(vector)
            scale=c if power==1 else 1./c if power==-1 else 1./(c*c)
            weights["metric_in"]=weights["metric_in"]/scale[None,:]
            weights["gauge"]=weights["gauge"]*scale[:,None]
            return flat(o,weights)
        self.w,self.ema,self.m,self.v=(move(x,k) for x,k in ((self.w,1),(self.ema,1),(self.m,-1),(self.v,-2)))

    def readout(self):
        # This computation belongs only to a checkpoint. Restore norms per output row.
        o=self.o
        xp=o.xp
        h=xp.log(self.v+1.e-16)
        z=h-h.mean()
        z=z*xp.rsqrt((z*z).mean()+1.e-12)
        frac=-.20+1.20*xp.sigmoid(z)
        mix=self.unravel(self.w+frac*(self.ema-self.w))
        ref=self.unravel(self.ema)
        for key,x in mix.items():
            if x.ndim<2: continue
            num=(ref[key]**2).sum(-1,keepdims=True)
            den=(x*x).sum(-1,keepdims=True)
            mix[key]=x*xp.sqrt((num+1.e-25)/(den+1.e-25))
        return mix
