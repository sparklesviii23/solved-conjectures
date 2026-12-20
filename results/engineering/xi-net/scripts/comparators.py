# (c) 2026 Vlad-Andrei Pomirleanu
"""Adapters for the identical split, stopping rule and metric code."""

import copy
from omega.training import Trainer as First


class Original(First):
    bank = None
    replays = 0

    def __init__(self, o, task, seed):
        super().__init__(o, task, seed)
        self.init_optimizer()

    def prepare(self, e):
        from omega.data import prepare

        b = prepare(e, self.task, self.cfg)
        b["raw"] = b["feats"]
        return b

    def device(self, b):
        return self.o.convert(b)

    def predict(self, b):
        return dict(X=super().predict(b))


class PairControl:
    bank = None
    replays = 0

    def __init__(self, o, task, seed, name):
        from evalkit.models import build
        from evalkit.run import inputs, predict, obj

        self.api = inputs, predict, obj
        self.o, self.task, self.name = o, task, name
        t = o.xp
        t.manual_seed(seed)
        t.use_deterministic_algorithms(False)
        with t.device(o.device):
            self.model = build(name, task)
        self.params = sum(v.numel() for v in self.model.parameters())
        self.opt = t.optim.Adam(self.model.parameters(), lr=0.001)
        self.ema = self.snapshot()
        self.step = 0

    def prepare(self, e):
        with self.o.xp.device("cpu"):
            return self.api[0](self.name, self.model, e, self.task)

    def device(self, b):
        x = tuple(v.to(self.o.device) for v in b)
        return dict(raw=x[0], args=x)

    def predict(self, b):
        t = self.o.xp
        self.model.eval()
        with t.no_grad(), t.device(self.o.device):
            result = self.api[1](self.name, self.model, b["args"])
        self.model.train()
        return dict(X=self.o.array(result))

    def update(self, b, y, lr):
        t = self.o.xp
        self.opt.zero_grad(set_to_none=True)
        self.opt.param_groups[0]["lr"] = lr
        with t.device(self.o.device):
            dt = ((y[:, None] - y[None]) ** 2).sum(-1).sqrt()
            value = self.api[2](self.name, self.model, b["args"], dt, t.ones_like(dt).triu(1))
            value.backward()
            t.nn.utils.clip_grad_norm_(self.model.parameters(), 1.0, error_if_nonfinite=True)
            self.opt.step()
        self.step += 1
        with t.no_grad():
            for k, v in self.model.state_dict().items():
                if v.is_floating_point():
                    self.ema[k].lerp_(v, 1 - min(0.998, self.step / (self.step + 9)))
        return value.detach()

    def snapshot(self, ema=False):
        return copy.deepcopy(self.ema if ema else self.model.state_dict())

    def restore(self, state):
        self.model.load_state_dict(state)
