"""Training and evaluation of KBC-Net variants (same optimiser, budget and checkpoint rules as the dense
baseline, GMT-Net v1 and BMH-Net).

Loss:  L = mean_{i<j} | |x_i - x_j| - d_ij |                         final coordinates, all pairs
         + 0.5 (mean over pivot pairs + mean over active edges) |d_hat - d|     operator distances
         + 0.02 E_rep / N                                               hard spheres (r_min)
         + 0.1 BCE(condensation logit, d < contact_cut)                 candidate cell pairs
Adam, learning rate 1e-3 with 100 warm-up steps and cosine decay over the budget, global gradient-norm clip 1.0,
fixed wall-clock budget of optimiser steps (evaluation not counted). The exponential moving average of the weights
is evaluated; the average with the best validation agreement is kept.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import math
import time

import mlx.core as mx
import mlx.nn as nn
import mlx.optimizers as optim
import numpy as np
from mlx.utils import tree_flatten, tree_map

from benchmarks import data as D
from benchmarks.train import metrics, summarize
from gmt import guard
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
    v = sup.valid.astype(mx.float32)
    edge = (mx.abs(out["dE"] - Dt[i, sup.nbr]) * v).sum() / mx.maximum(v.sum(), 1.0)
    L = fin + W_OP * (piv + edge) + W_REP * repulsion(out["X"], model.cfg.r_min) / N
    bce = mx.array(0.0)
    if out["cond"] is not None:
        c = out["cond"]
        y = (Dt[c["ci"][:, None], c["cj"]] < model.cfg.contact_cut).astype(mx.float32)
        ok = c["ok"].astype(mx.float32)
        bce = (nn.losses.binary_cross_entropy(c["logit"], y, reduction="none") * ok).sum() / mx.maximum(ok.sum(), 1.0)
        L = L + W_BCE * bce
    return L, (fin, piv, edge, bce)


def loss_fn(model, b: Batch):
    return loss_terms(model, b)[0]


def predict(model, b: Batch, record=None):
    out = model(b.inp, record=record, lean=False)
    mx.eval(out["X"], out["dP"], out["dE"])
    guard.finite(out["X"], out["dP"], out["dE"], what="KBC forward")
    return np.array(out["X"], np.float64), out


def evaluate(model, batches):
    model.eval()
    rows = []
    for b in batches:
        t0 = time.perf_counter()
        Xp, out = predict(model, b)
        dt = time.perf_counter() - t0
        r = metrics(Xp, b)
        r.update(N=b.N, seed=b.ex["seed"], variant=b.ex["variant"], latency_ms=dt * 1e3, prep_ms=b.prep_ms)
        rows.append(r)
    model.train()
    return rows


def condensate_quality(out, ex):
    """Precision (dynamic edges inside a realised contact block) and contact-pair recall of the dynamic slots."""
    from .model import K_DYN
    nb, ok = np.array(out["sup"].nbr[:, :K_DYN]), np.array(out["sup"].valid[:, :K_DYN])
    i, m = np.nonzero(ok)
    j = nb[i, m]
    hit, rec = np.zeros(len(i), bool), []
    for a, c in ex["contacts"]:
        (sa, ea), (sb, eb) = ex["segs"][a], ex["segs"][c]
        blk = ((i >= sa) & (i < ea) & (j >= sb) & (j < eb)) | ((i >= sb) & (i < eb) & (j >= sa) & (j < ea))
        hit |= blk
        rec.append(bool(blk.any()))
    return dict(edges=int(len(i)), hits=int(hit.sum()), recall=float(np.mean(rec)) if rec else float("nan"))


def train(model, train_set, val_set, budget_s, lr=1e-3, seed=0, eval_every_s=60.0, log=print):
    opt = optim.Adam(learning_rate=lr)
    opt.init(model.trainable_parameters())
    vg = nn.value_and_grad(model, lambda *a: _terms(model, *a)[0])

    def update(inp, Dt, mask):
        loss, grads = vg(inp, Dt, mask)
        grads, gnorm = optim.clip_grad_norm(grads, 1.0)
        opt.update(model, grads)
        return loss, gnorm

    rng = np.random.default_rng(seed)
    t_train, t_last, step = 0.0, 0.0, 0
    step_times = {N: [] for N in D.SIZES}
    losses, norms, curve = [], [], []
    best = (-1.0, None, 0)
    ema = tree_map(lambda a: a, model.trainable_parameters())
    mx.reset_peak_memory()
    while True:
        b = train_set[int(rng.integers(len(train_set)))]
        t0 = time.perf_counter()
        frac = min(1.0, t_train / budget_s)
        opt.learning_rate = lr * min(1.0, (step + 1) / WARMUP) * (LR_END + (1 - LR_END) * 0.5 * (1 + math.cos(math.pi * frac)))
        loss, gnorm = update(b.inp, b.Dt, b.mask)
        k = min(EMA, (1.0 + step) / (10.0 + step))
        ema = tree_map(lambda e, q: k * e + (1 - k) * q, ema, model.trainable_parameters())
        mx.eval(model.parameters(), opt.state, ema, loss, gnorm)
        dt = time.perf_counter() - t0
        assert mx.all(mx.isfinite(loss)).item() and mx.all(mx.isfinite(gnorm)).item(), "non-finite loss or gradient"
        t_train += dt
        step += 1
        step_times[b.N].append(dt)
        losses.append(float(loss.item()))
        norms.append(float(gnorm.item()))
        done = t_train >= budget_s
        if t_train - t_last >= eval_every_s or done:
            t_last = t_train
            raw = tree_map(lambda a: a, model.trainable_parameters())
            model.update(ema)
            rows = evaluate(model, val_set)
            model.update(raw)
            score = float(np.mean([r["agreement"] for r in rows]))
            rm, co = (float(np.mean([r[k] for r in rows])) for k in ("rmsd", "contacts"))
            curve.append(dict(t=t_train, step=step, val_agreement=score, val_rmsd=rm, val_contacts=co,
                              train_loss=float(np.mean(losses[-50:]))))
            log(f"  t={t_train:6.0f}s step={step:5d} loss={np.mean(losses[-50:]):.3f} gnorm={np.median(norms[-50:]):.1f} "
                f"val_agreement={score:.4f} val_rmsd={rm:.2f} val_contacts={co:.2f}")
            if score > best[0]:
                best = (score, ema, step)
        if done:
            break
    peak_train = mx.get_peak_memory()
    model.update(best[1])
    mx.eval(model.parameters())
    counts = {N: sum(1 for b in train_set if b.N == N) for N in D.SIZES}
    mean_step = {N: float(np.mean(v)) if v else None for N, v in step_times.items()}
    epoch_s = float(sum(counts[N] * mean_step[N] for N in D.SIZES if mean_step[N] is not None))
    return dict(steps=step, train_seconds=t_train, epochs=step / len(train_set), epoch_seconds=epoch_s,
                mean_step_s={str(k): v for k, v in mean_step.items()}, best_step=best[2],
                best_val_agreement=best[0], peak_train_mb=peak_train / 2 ** 20, curve=curve)


def grad_report(model, b: Batch):
    loss, grads = nn.value_and_grad(model, loss_fn)(model, b)
    mx.eval(loss, grads)
    return float(loss.item()), [(k, bool(mx.all(mx.isfinite(g)).item()), float(mx.abs(g).max().item()))
                                for k, g in tree_flatten(grads)]


__all__ = ["loss_fn", "loss_terms", "predict", "evaluate", "train", "grad_report", "condensate_quality", "summarize"]
