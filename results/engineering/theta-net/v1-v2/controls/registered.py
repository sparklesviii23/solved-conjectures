# (c) 2026 Vlad-Andrei Pomirleanu
"""Local reference implementations with a shared input and optimizer boundary."""

from hashlib import sha256
import numpy as np
from scipy.linalg import solve_triangular
from omega.data import prepare as layout
from omega.training import Trainer
from sigma.ribbon import raw_matching


def derive(features):
    n = len(features)
    basis = features[:, :4]
    symbols = basis.argmax(1)
    if not np.array_equal(basis, np.eye(4)[symbols]):
        raise ValueError("Invalid symbols")
    mate = raw_matching(symbols)
    i = np.where(mate > np.arange(n))[0]
    edges = np.column_stack((i, mate[i])).astype(np.int64)
    g = np.eye(n, k=1) + np.eye(n, k=-1)
    for i, j in edges:
        g[i, j] = g[j, i] = 1.5
    pos = np.arange(n)[:, None] * 2 * np.pi / 2 ** np.arange(2, 10)
    x = np.column_stack([basis, np.sin(pos), np.cos(pos)])
    seed = int(sha256(g.astype("<f4").tobytes()).hexdigest()[:8], 16)
    rng = np.random.default_rng(seed)
    t = np.linalg.cholesky(np.diag(g.sum(1) + 0.25) - g)
    v = solve_triangular(t.T, rng.normal(size=(n, 256)), lower=False)
    v /= np.sqrt(np.mean(v * v, axis=1, keepdims=True))
    m = (v + 0.15 * rng.normal(size=v.shape)).reshape(n, 64, 4).transpose(1, 0, 2).copy()
    return dict(feats=x.astype("f"), chords=edges, M=m.astype("f"))


def observations(e, task):
    if task in ("R1", "Scratch"):
        return derive(e["feats"][:, :4])
    return {k: e[k] for k in ("feats", "M", "chords")}


class Original:
    def __init__(self, o, task, seed):
        self.o = o
        self.task = "R1" if task == "Scratch" else task
        self.tr = Trainer(o, self.task, seed)
        self.tr.init_optimizer()
        self.params = self.tr.params

    def prepare(self, e):
        return layout(observations(e, self.task), self.task, self.tr.cfg)

    def update(self, b, y, rate):
        return self.tr.update(self.o.convert(b), self.o.array(y), rate)

    def snapshot(self):
        return self.tr.snapshot(ema=True)

    def predict(self, b, w):
        saved = self.tr.snapshot()
        try:
            self.tr.restore(w)
            return self.o.numpy(self.tr.predict(self.o.convert(b))).copy(), {}
        finally:
            self.tr.restore(saved)


class PairReference:
    def __init__(self, o, task, seed, name):
        from dense_local import DenseConfig, DensePairTensor
        from mlx.utils import tree_flatten, tree_map
        import mlx.optimizers as optim
        import mlx.nn as nn

        self.o = o
        self.task = task
        xp = o.xp
        xp.random.seed(seed)
        self.model = DensePairTensor(DenseConfig(c_z=64 if name == "Dense" else 78, L=6))
        if name == "Pairmixer":
            self.model.blocks = [b[:2] + b[-1:] for b in self.model.blocks]
        elif name != "Dense":
            raise ValueError(name)
        self.opt = optim.Adam(learning_rate=0.001, bias_correction=True)
        self.clip = optim.clip_grad_norm
        self.step = 0
        self.ema = tree_map(lambda v: v, self.model.parameters())
        self.params = sum(v.size for _, v in tree_flatten(self.ema))
        self.tree = tree_map

        def objective(model, b, y):
            d = model(b["feats"], b["M"], b["adj"])
            return (xp.abs(d - y) * b["triu"]).sum() / b["triu"].sum()

        self.vg = nn.value_and_grad(self.model, objective)
        xp.eval(self.ema)

    def prepare(self, e):
        x = observations(e, self.task)
        n = len(x["feats"])
        adj = np.zeros((n, n), np.int32)
        i, j = x["chords"].T
        adj[i, j] = adj[j, i] = 1
        return dict(feats=x["feats"], M=x["M"], adj=adj, triu=np.triu(np.ones((n, n), "f"), 1))

    def update(self, b, y, rate):
        o = self.o
        self.step += 1
        self.opt.learning_rate = rate
        value, g = self.vg(self.model, o.convert(b), o.array(y))
        g, norm = self.clip(g, 1.0)
        self.opt.update(self.model, g)
        amount = 1 - min(0.998, self.step / (self.step + 9))
        self.ema = self.tree(lambda a, b: a + amount * (b - a), self.ema, self.model.parameters())
        o.xp.eval(self.model.parameters(), self.opt.state, self.ema, value, norm)
        o.finite(value, norm)
        return value

    def snapshot(self):
        from mlx.utils import tree_flatten

        return dict(tree_flatten(self.ema))

    def predict(self, b, w):
        from mlx.utils import tree_unflatten
        from dense_local import classical_mds

        saved = self.tree(lambda a: a, self.model.parameters())
        try:
            self.model.update(tree_unflatten(list(w.items())))
            t = self.o.convert(b)
            d = self.model(t["feats"], t["M"], t["adj"])
            self.o.finite(d)
            z = self.o.numpy(d).astype(float)
            return classical_mds(0.5 * (z + z.T)), {}
        finally:
            self.model.update(saved)
