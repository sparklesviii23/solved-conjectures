"""EXP 13: 40-step training of the native Alpert block (Level 2) on a pair-matrix regression target.

N = 512 (family A, dual tree, b = 32), C = 128, r = 8, a stack of ``depth`` native blocks evaluated
through ``native_dense_forward`` (the same function as AlpertNative, differentiable). Input: 128
generator channels; target: 128 other generator channels; loss: mean squared error on real entries.
Adam, lr 1e-3. Records the loss curve and per-step gradient norm.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
import memguard  # noqa: E402

GUARD = memguard.install(10.5)
import mlx.core as mx  # noqa: E402
import mlx.optimizers as optim  # noqa: E402
from mlx.utils import tree_flatten  # noqa: E402
from graph_families import PairGenerator, family_a  # noqa: E402
from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.alpert_native import AlpertNative, gauss_rows, legendre_basis, native_dense_decompress, native_dense_forward  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams  # noqa: E402


def setup(n=512, b=32, r=8, C=128, depth=4, seed=1):
    g = family_a(n, seed)
    lay = build_layout(g, "dual_tree", b=b)
    plan = leaf_plan(g, lay, 1.0)
    eng = AlpertNative(lay, plan.far.numpy(), rank=r, p=r, groups=1)
    gen = PairGenerator(g, seed=5, noise=1e-3)
    z0 = torch.stack([gen.channel(0, i) for i in range(C)], -1)
    tg = torch.stack([gen.channel(1, i) for i in range(C)], -1)
    zp, mask = TriangleStack.to_leaf_order(z0 / z0.std(), lay)
    tp, _ = TriangleStack.to_leaf_order(tg / tg.std(), lay)
    st = eng.compress_dense(zp.numpy())
    stack = TriangleStack(depth, C, C, seed=1)
    params = []
    for blk in stack.blocks:
        bp = BlockParams.from_torch(blk)
        params.append(dict(ln_in_w=bp.ln_in_w, ln_in_b=bp.ln_in_b, w_ab=bp.w_ab, w_g=bp.w_g, w_z=bp.w_z * 0.1,
                           ln_out_w=bp.ln_out_w, ln_out_b=bp.ln_out_b))
    rows = gauss_rows(b, r)
    Phi = legendre_basis(b, r)
    ctx = dict(M=lay.m, b=b, Phi=mx.array(Phi.astype(np.float32)), P=mx.array(np.linalg.inv(Phi[rows]).astype(np.float32)),
               rows=mx.array(rows.astype(np.int32)), near_pairs=eng.base.st.near_pairs, far_pairs=eng.base.st.far_pairs,
               near_mask=eng.base.near_mask, direction=None)
    near0 = st.near.full().astype(mx.float32)
    core0 = st.core.astype(mx.float32)
    real = mx.array((lay.perm < lay.n).astype(np.float32))
    W = (real[:, None] * real[None, :])[..., None]
    return dict(params=params, ctx=ctx, near0=near0, core0=core0, target=mx.array(tp.numpy()), W=W,
                directions=[blk.direction for blk in stack.blocks])


def make_loss(S):
    def loss_fn(params):
        near, core = S["near0"], S["core0"]
        for i, d in enumerate(S["directions"]):
            p = params[f"block{i}"]
            S["ctx"]["direction"] = d
            near, core = native_dense_forward(near, core, p, S["ctx"])
        out = native_dense_decompress(near, core, S["ctx"])
        return mx.sum(S["W"] * (out - S["target"]) ** 2) / (mx.sum(S["W"]) * out.shape[-1])
    return loss_fn


def train(steps=40, lr=1e-3, **kw):
    S = setup(**kw)
    loss_and_grad = mx.value_and_grad(make_loss(S))
    opt = optim.Adam(learning_rate=lr)
    params = {f"block{i}": p for i, p in enumerate(S["params"])}
    hist, gnorm = [], []
    for _ in range(steps):
        loss, grads = loss_and_grad(params)
        gn = float(mx.sqrt(sum(mx.sum(v * v) for _, v in tree_flatten(grads))))
        params = opt.apply_gradients(grads, params)
        mx.eval(params, opt.state)
        hist.append(float(loss))
        gnorm.append(gn)
    return dict(loss=hist, grad_norm=gnorm, finite=bool(np.isfinite(hist).all() and np.isfinite(gnorm).all()))


if __name__ == "__main__":
    out = {}
    for r in (8, 16):  # r = 32 (complete basis) exceeds the 10.5 GB guard under autograd at this size
        res = train(r=r)
        out[f"r{r}"] = res
        mx.clear_cache()
        print("r", r, "loss", [round(x, 5) for x in res["loss"][::5]], "->", round(res["loss"][-1], 5), "finite", res["finite"])
    out["guard_max_gb"] = GUARD.max_seen_gb
    (ROOT / "results" / "v4_alpert_training.json").write_text(json.dumps(out, indent=1))
