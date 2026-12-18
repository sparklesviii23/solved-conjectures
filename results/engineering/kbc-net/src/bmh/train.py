"""Training and evaluation of BMH-Net variants (same loss, optimiser and budget rules as GMT-Net v1).

Loss (K fibers, d_ij = |x_i - x_j| over all pairs i < j of the training structure):
  err_k = mean_{i<j} |d^(k)_ij - d_ij|
  L = min_k err_k + 0.1 mean_k err_k + 0.1 CE(softmax(-E), argmin_k err_k) + 0.1 R_cool + 0.01 E_rep / N
Adam, learning rate 1e-3 with 100 warm-up steps, global gradient-norm clip 1.0, fixed wall-clock budget
of optimiser steps (evaluation not counted), checkpoint with the best validation agreement kept.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import time

import mlx.core as mx
import mlx.nn as nn
import mlx.optimizers as optim
import numpy as np
from mlx.utils import tree_flatten, tree_map

from benchmarks import data as D
from benchmarks.train import metrics, summarize
from gmt import guard
from .data import Batch


def pdist(X):
    d = X[..., :, None, :] - X[..., None, :, :]
    return mx.sqrt((d * d).sum(-1) + 1e-8)


def loss_fn(model, b: Batch):
    out = model(b.inp)
    Dp = pdist(out["X"])
    err = (mx.abs(Dp - b.Dt[None]) * b.mask[None]).sum(axis=(1, 2)) / b.mask.sum()
    best = mx.argmin(mx.stop_gradient(err))
    sel = nn.losses.cross_entropy(-out["energy"][None], best[None]).mean()
    return err.min() + 0.1 * err.mean() + 0.1 * sel + 0.1 * out["cool"] + 0.01 * out["rep"] / b.N


def predict(model, b: Batch, record=None):
    out = model(b.inp, record=record)
    mx.eval(out["X"], out["energy"])
    guard.finite(out["X"], out["energy"], what="BMH forward")
    k = int(mx.argmin(out["energy"]).item())
    X = np.array(out["X"], np.float64)
    return X[k], dict(fiber=k, all=X)


def evaluate(model, batches):
    rows = []
    for b in batches:
        t0 = time.perf_counter()
        Xp, extra = predict(model, b)
        dt = time.perf_counter() - t0
        r = metrics(Xp, b)
        r.update(N=b.N, seed=b.ex["seed"], variant=b.ex["variant"], latency_ms=dt * 1e3, prep_ms=b.prep_ms)
        oracle = [D.kabsch_rmsd(x, b.ex["X"]) for x in extra["all"]]
        r.update(oracle_rmsd=float(min(oracle)), fiber=extra["fiber"])
        rows.append(r)
    return rows


def train(model, train_set, val_set, budget_s, lr=1e-3, seed=0, eval_every_s=90.0, log=print):
    sched = optim.join_schedules([optim.linear_schedule(1e-5, lr, 100), lambda _: lr], [100])
    opt = optim.Adam(learning_rate=sched)
    vg = nn.value_and_grad(model, loss_fn)
    rng = np.random.default_rng(seed)
    t_train, t_last, step = 0.0, 0.0, 0
    step_times = {N: [] for N in D.SIZES}
    losses, curve = [], []
    best = (-1.0, None, 0)
    mx.reset_peak_memory()
    while True:
        b = train_set[int(rng.integers(len(train_set)))]
        t0 = time.perf_counter()
        loss, grads = vg(model, b)
        grads, gnorm = optim.clip_grad_norm(grads, 1.0)
        opt.update(model, grads)
        mx.eval(model.parameters(), opt.state, loss, gnorm)
        dt = time.perf_counter() - t0
        assert mx.all(mx.isfinite(loss)).item() and mx.all(mx.isfinite(gnorm)).item(), "non-finite loss or gradient"
        t_train += dt
        step += 1
        step_times[b.N].append(dt)
        losses.append(float(loss.item()))
        done = t_train >= budget_s
        if t_train - t_last >= eval_every_s or done:
            t_last = t_train
            score = float(np.mean([r["agreement"] for r in evaluate(model, val_set)]))
            curve.append(dict(t=t_train, step=step, val_agreement=score, train_loss=float(np.mean(losses[-50:]))))
            log(f"  t={t_train:6.0f}s step={step:5d} loss={np.mean(losses[-50:]):.3f} val_agreement={score:.4f}")
            if score > best[0]:
                best = (score, tree_map(lambda a: a, model.parameters()), step)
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


__all__ = ["loss_fn", "predict", "evaluate", "train", "grad_report", "summarize"]
