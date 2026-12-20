# (c) 2026 Vlad-Andrei Pomirleanu
"""Vlad-Andrei Pomirleanu."""
import torch as mx
from torch import nn
from .krein import repulsion
from .data import Batch
W_OP, W_REP, W_BCE = 0.5, 0.02, 0.1
WARMUP, LR_END, EMA = 100, 0.05, 0.998


def pdist(X):
    d = X[:, None] - X[None]
    return mx.sqrt((d * d).sum(-1) + 1e-8)


def loss_terms(model, b: Batch):
    return _terms(model, b.inp, b.Dt, b.mask)


def _terms(model, inp, Dt, mask):
    out = model(inp, lean=False)
    sup = out["sup"]
    N = Dt.shape[0]
    i = mx.arange(N)[:, None]
    fin = (mx.abs(pdist(out["X"]) - Dt) * mask).sum() / mask.sum()
    piv = mx.abs(out["dP"] - Dt[:, sup.piv]).mean()
    v = sup.valid.to(mx.float32)
    edge = (mx.abs(out["dE"] - Dt[i, sup.nbr]) * v).sum() / mx.clamp_min(v.sum(), 1.0)
    L = fin + W_OP * (piv + edge) + W_REP * repulsion(out["X"], model.cfg.r_min) / N
    bce = mx.tensor(0.0)
    if out["cond"] is not None:
        c = out["cond"]
        y = (Dt[c["ci"][:, None], c["cj"]] < model.cfg.contact_cut).to(mx.float32)
        ok = c["ok"].to(mx.float32)
        bce = (nn.functional.binary_cross_entropy_with_logits(c["logit"], y, reduction="none") * ok).sum() / mx.clamp_min(ok.sum(), 1.0)
        L = L + W_BCE * bce
    return L, (fin, piv, edge, bce)


