"""Shared training and evaluation loop for GMT-Net variants and the dense pair-tensor baseline.

Loss (GMT-Net, K fibers, distances d_ij = |x_i - x_j| over all pairs i < j):
  err_k = mean_{i<j} |d^(k)_ij - d_ij|
  L = min_k err_k + 0.1 mean_k err_k + 0.1 CE(softmax(-E), argmin_k err_k) + 0.1 R_cool + 0.01 E_rep / N
Loss (dense): L = mean_{i<j} |d_hat_ij - d_ij|.
Both losses see only distances, so neither model can tell a structure from its mirror image; RMSD is
reported after O(3) Kabsch alignment (reflection allowed).

Budget: every model trains for the same wall-clock seconds of optimiser steps (evaluation time is not
counted). Adam, learning rate 1e-3 with 100 warm-up steps, global gradient-norm clip 1.0. The
checkpoint with the best validation agreement score is kept.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import time
from dataclasses import dataclass

import mlx.core as mx
import mlx.nn as nn
import mlx.optimizers as optim
import numpy as np
from mlx.utils import tree_flatten, tree_map

from baselines.dense_pair_tensor import DensePairTensor, classical_mds
from benchmarks import data as D
from gmt import guard
from gmt.associative_coupling import topk_exact
from gmt.model import GMTNet
from gmt.near_strip import static_edges

K_CORR = 4
WINDOW = 4


@dataclass
class Batch:
    N: int
    feats: mx.array
    M: mx.array
    se: object
    adj: mx.array
    Dt: mx.array
    mask: mx.array
    ex: dict


def prepare(ex, use_ensemble=True):
    N = ex["N"]
    Mn = ex["M"]
    ci, cv = topk_exact(Mn, K_CORR, WINDOW) if use_ensemble else (None, None)
    se = static_edges(N, WINDOW, ex["chords"], ci, cv)
    adj = np.zeros((N, N), np.int32)
    if len(ex["chords"]):
        c = ex["chords"]
        adj[c[:, 0], c[:, 1]] = adj[c[:, 1], c[:, 0]] = 1
    Dt = D.dmat(ex["X"]).astype(np.float32)
    mask = np.triu(np.ones((N, N), np.float32), 1)
    return Batch(N, mx.array(ex["feats"]), mx.array(Mn), se, mx.array(adj), mx.array(Dt), mx.array(mask), ex)


def pdist(X):
    d = X[..., :, None, :] - X[..., None, :, :]
    return mx.sqrt((d * d).sum(-1) + 1e-8)


def gmt_loss(model, b: Batch):
    out = model(b.feats, b.M if model.cfg.use_ensemble else None, b.se)
    Dp = pdist(out["X"])
    err = (mx.abs(Dp - b.Dt[None]) * b.mask[None]).sum(axis=(1, 2)) / b.mask.sum()
    best = mx.argmin(mx.stop_gradient(err))
    sel = nn.losses.cross_entropy(-out["energy"][None], best[None]).mean()
    return err.min() + 0.1 * err.mean() + 0.1 * sel + 0.1 * out["cool"] + 0.01 * out["rep"] / b.N


def dense_loss(model, b: Batch):
    Dp = model(b.feats, b.M, b.adj)
    return (mx.abs(Dp - b.Dt) * b.mask).sum() / b.mask.sum()


def is_gmt(model):
    return isinstance(model, GMTNet)


def predict(model, b: Batch, record=None):
    """Predicted coordinates (N, 3) as numpy, plus extras."""
    if is_gmt(model):
        out = model(b.feats, b.M if model.cfg.use_ensemble else None, b.se, record=record)
        guard.finite(out["X"], out["energy"], what="GMT forward")
        k = int(mx.argmin(out["energy"]).item())
        X = np.array(out["X"], np.float64)
        return X[k], dict(fiber=k, all=X)
    Dp = model(b.feats, b.M, b.adj)
    guard.finite(Dp, what="dense forward")
    Dn = np.array(Dp, np.float64)
    Dn = 0.5 * (Dn + Dn.T)
    return classical_mds(Dn, 3), dict(D_raw=Dn)


def metrics(Xp, b: Batch):
    Xt = b.ex["X"]
    Dp = D.dmat(Xp)
    Dt = D.dmat(Xt)
    return dict(rmsd=D.kabsch_rmsd(Xp, Xt), agreement=D.agreement(Dp, Dt), overlap=D.overlap_rate(Dp),
                contacts=D.contact_recovery(Dp, b.ex))


def evaluate(model, batches, timing=False):
    rows = []
    for b in batches:
        t0 = time.perf_counter()
        Xp, extra = predict(model, b)
        dt = time.perf_counter() - t0
        r = metrics(Xp, b)
        r.update(N=b.N, seed=b.ex["seed"], variant=b.ex["variant"], latency_ms=dt * 1e3)
        if is_gmt(model):
            oracle = [D.kabsch_rmsd(x, b.ex["X"]) for x in extra["all"]]
            r.update(oracle_rmsd=float(min(oracle)), fiber=extra["fiber"])
        rows.append(r)
    return rows


def summarize(rows):
    out = {}
    for key in ("all",) + D.SIZES:
        sel = [r for r in rows if key == "all" or r["N"] == key]
        if not sel:
            continue
        out[str(key)] = {m: float(np.mean([r[m] for r in sel])) for m in sel[0] if
                         m not in ("N", "seed", "variant", "fiber")}
        out[str(key)]["count"] = len(sel)
    return out


def train(model, train_set, val_set, budget_s, lr=1e-3, seed=0, eval_every_s=90.0, log=print):
    loss_fn = gmt_loss if is_gmt(model) else dense_loss
    sched = optim.join_schedules([optim.linear_schedule(1e-5, lr, 100), lambda _: lr], [100])
    opt = optim.Adam(learning_rate=sched)
    vg = nn.value_and_grad(model, loss_fn)
    rng = np.random.default_rng(seed)
    t_train, t_last, step = 0.0, 0.0, 0
    step_times = {N: [] for N in D.SIZES}
    losses = []
    best = (-1.0, None, 0)
    mx.reset_peak_memory()
    curve = []
    while True:
        b = train_set[int(rng.integers(len(train_set)))]
        t0 = time.perf_counter()
        loss, grads = vg(model, b)
        grads, gnorm = optim.clip_grad_norm(grads, 1.0)
        opt.update(model, grads)
        mx.eval(model.parameters(), opt.state, loss, gnorm)
        dt = time.perf_counter() - t0
        assert np.isfinite(loss.item()) and np.isfinite(gnorm.item()), "non-finite loss or gradient"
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
    """Finite / non-zero status of every parameter gradient."""
    loss_fn = gmt_loss if is_gmt(model) else dense_loss
    loss, grads = nn.value_and_grad(model, loss_fn)(model, b)
    mx.eval(loss, grads)
    rows = []
    for k, g in tree_flatten(grads):
        rows.append((k, bool(mx.all(mx.isfinite(g)).item()), float(mx.abs(g).max().item())))
    return float(loss.item()), rows


def dense_for_budget(n_target, L=4, heads=4, n_in=D.N_IN):
    """Smallest c_z (multiple of heads) whose dense parameter count reaches n_target."""
    from gmt.model import n_params
    best = None
    for c in range(32, 257, heads):
        from baselines.dense_pair_tensor import DenseConfig
        m = DensePairTensor(DenseConfig(n_in=n_in, c_z=c, L=L, heads=heads))
        p = n_params(m)
        if best is None or abs(p - n_target) < abs(best[1] - n_target):
            best = (c, p)
        if p > n_target:
            break
    return best
