# (c) 2026 Vlad-Andrei Pomirleanu
"""One-sample training and serial validation with explicit synchronization."""

from .config import Config
from .data import prepare
from .model import count, forward, initialize, torch_model
from .objective import loss


class Trainer:
    def __init__(self, o, task, seed, cfg=Config()):
        self.o, self.cfg, self.task = o, cfg, task
        self.step = 0
        self.ema = None
        self.records = None
        self.recorded_update = None
        if o.is_torch:
            self.model = torch_model(o, cfg, seed)
            self.w = self.model.weights
        else:
            self.w = o.convert(initialize(cfg, seed))
            o.sync(self.w)
        self.params = count(self.w)
        self.opt = None

    def batch(self, e):
        return self.o.convert(prepare(e, self.task, self.cfg))

    def predict(self, b):
        o = self.o
        o.lean = b["layout"].n > self.cfg.chunk
        try:
            if o.is_torch:
                with o.xp.no_grad():
                    out = self.model(b)
            else:
                out = forward(o, self.w, b, self.cfg)
            o.finite(out)
            return out["X"]
        finally:
            o.lean = False

    def init_optimizer(self, ema=True, record=False):
        o = self.o
        if o.is_torch:
            self.opt = o.xp.optim.Adam(
                self.model.parameters(), lr=0.001, fused=True if o.device == "cuda" else None
            )
            if record and o.device == "cuda":
                from .replay import Optimizer, Records

                self.records = Records(self)
                self.recorded_update = Optimizer(self)
            if ema:
                self.ema = {k: v.detach().clone() for k, v in self.w.items()}
        else:
            self.opt = (
                {k: v * 0 for k, v in self.w.items()},
                {k: v * 0 for k, v in self.w.items()},
            )
            if ema:
                self.ema = dict(self.w)

    def update(self, b, y, lr):
        o = self.o
        self.step += 1
        rate = 1 - min(0.998, self.step / (self.step + 9))
        if o.is_torch:
            if self.recorded_update is not None:
                if y is None:
                    raise ValueError("A target is required for a recorded update")
                return self.recorded_update.apply(b, y, lr, rate)
            self.opt.param_groups[0]["lr"] = lr
            self.opt.zero_grad(set_to_none=True)
            params = list(self.model.parameters())
            out = self.model(b)
            value = loss(o, b, out, y, self.cfg) if y is not None else (out["X"] ** 2).mean()
            o.finite(value, out)
            value.backward()
            if any(p.grad is None for p in params):
                raise ValueError("Missing gradient")
            # A finite global norm implies that every gradient entry is finite.
            o.xp.nn.utils.clip_grad_norm_(params, 1.0, error_if_nonfinite=True)
            self.opt.step()
            if self.ema is not None:
                o.xp._foreach_lerp_(
                    list(self.ema.values()), [v.detach() for v in self.w.values()], rate
                )
            o.finite(params)
            return value.detach()

        def f(w):
            out = forward(o, w, b, self.cfg)
            value = loss(o, b, out, y, self.cfg) if y is not None else (out["X"] ** 2).mean()
            return value, out

        (value, out), g = o.xp.value_and_grad(f)(self.w)
        norm = o.xp.sqrt(sum((gi * gi).sum() for gi in g.values()))
        o.finite(value, out, norm)
        alpha = 1 / o.clip(norm + 1e-6, 1.0, 1e30)
        m, v = self.opt
        t = self.step
        for k, wi in self.w.items():
            gi = g[k] * alpha
            m[k] = 0.9 * m[k] + 0.1 * gi
            v[k] = 0.999 * v[k] + 0.001 * gi * gi
            self.w[k] = wi - lr * (m[k] / (1 - 0.9**t)) / (o.xp.sqrt(v[k] / (1 - 0.999**t)) + 1e-8)
            if self.ema is not None:
                self.ema[k] = self.ema[k] + rate * (self.w[k] - self.ema[k])
        o.xp.eval(self.w, m, v, self.ema or {})
        o.finite(self.w)
        return value

    def snapshot(self, ema=False):
        source = self.ema if ema else self.w
        if self.o.is_torch:
            return {k: v.detach().clone() for k, v in source.items()}
        return dict(source)

    def restore(self, weights):
        if self.o.is_torch:
            self.w.load_state_dict(weights)
        else:
            self.w = dict(weights)
