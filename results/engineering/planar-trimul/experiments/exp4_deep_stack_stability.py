"""EXP 4: error propagation through 48 stacked triangle multiplicative blocks + gradient flow.

Forward audit (N = 512, family A, C_z = C_h = 128, b = 32, eta = 1): a 48-block stack of
alternating outgoing / incoming gated updates with residuals and random weights (scaled
1/sqrt(fan_in)) is run from z_0 = 128 generator channels of the graph. The stack is
permuted once into leaf order and unpermuted once at the end.

  drift_l  = ||z_l(approx) - z_l(dense)||_F / ||z_l(dense)||_F   (independent trajectories)
  local_l  = ||y_l(approx) - y_l(dense)||_F / ||y_l(dense)||_F   (contraction only, on the dense
             trajectory's input to block l)

Uniform ranks r in {4, 8, 16, 32} and a layer-adaptive schedule: at each block the smallest
r in {4, 8, 16, 32} whose local error is below tau = 2e-3, otherwise dense for that block.

Gradient audit (N = 256, C = 32, b = 32, depth 48, activation checkpointing): gradients of
a fixed regression loss with respect to every block's weights, dense vs H^2 (r = 16), and
40 Adam steps of training for both.
"""
from __future__ import annotations

import copy
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
from torch.utils.checkpoint import checkpoint

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
from graph_families import family_a, PairGenerator  # noqa: E402
from planar_trimul import H2Config, build_layout, leaf_plan  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402

RANKS = (4, 8, 16, 32)
TAU = 2e-3


def rel(a, b):
    return float((a - b).norm() / b.norm())


def configure_all(stack, mode, plan, rank, device):
    for blk in stack.blocks:
        if mode == "dense":
            blk.configure("dense")
        else:
            blk.configure("h2", plan=plan, cfg=H2Config(rank=rank), device=device)


@torch.no_grad()
def forward_audit(n=512, c=128, depth=48, b=32):
    g = family_a(n, seed=0)
    lay = build_layout(g, "planar_2d_spectral", b=b)
    plan = leaf_plan(g, lay, eta=1.0)
    gen = PairGenerator(g, seed=4, noise=1e-3)
    z0 = torch.stack([gen.channel(0, i) for i in range(c)], -1)
    z0 = z0 / z0.std()
    zp, mask = TriangleStack.to_leaf_order(z0, lay)
    dense = TriangleStack(depth, c, c, seed=0)
    configure_all(dense, "dense", None, 0, "cpu")
    # all trajectories advance together, so no per-layer states need to be stored
    approx = {r: copy.deepcopy(dense) for r in RANKS}
    for r in RANKS:
        configure_all(approx[r], "h2", plan, r, "cpu")
    adaptive = copy.deepcopy(dense)
    names = [*RANKS, "adaptive"]
    zs = {k: zp for k in names}
    z_ref = zp
    local = {r: [] for r in RANKS}
    drift = {str(k): [] for k in names}
    schedule = []
    t0 = time.time()
    for l, blk in enumerate(dense.blocks):
        zn = blk.ln_in(z_ref)
        a = (torch.sigmoid(blk.a_g(zn)) * blk.a_p(zn) * mask[..., None]).permute(2, 0, 1).contiguous()
        bb = (torch.sigmoid(blk.b_g(zn)) * blk.b_p(zn) * mask[..., None]).permute(2, 0, 1).contiguous()
        y_ref = blk.contract(a, bb)
        for r in RANKS:
            local[r].append(rel(approx[r].blocks[l].contract(a, bb), y_ref))
        ok = [r for r in RANKS if local[r][-1] < TAU]
        schedule.append(ok[0] if ok else 0)
        ablk = adaptive.blocks[l]
        if schedule[-1]:
            ablk.configure("h2", plan=plan, cfg=H2Config(rank=schedule[-1]), device="cpu")
        z_ref = z_ref + blk(z_ref, mask)
        for k in names:
            stack = adaptive if k == "adaptive" else approx[k]
            zs[k] = zs[k] + stack.blocks[l](zs[k], mask)
            drift[str(k)].append(rel(zs[k], z_ref))
        print("layer", l, "local", {r: f"{local[r][-1]:.1e}" for r in RANKS},
              "drift", {k: f"{drift[str(k)][-1]:.1e}" for k in names}, f"{time.time() - t0:.0f}s", flush=True)
    states = [z_ref]
    out_dense = TriangleStack.from_leaf_order(states[-1], lay)
    return dict(n=n, c=c, depth=depth, b=b, far_fraction=plan.far_fraction, local={str(k): v for k, v in local.items()},
                drift=drift, schedule=schedule, tau=TAU,
                adaptive_dense_layers=int(sum(r == 0 for r in schedule)),
                final_norm=float(out_dense.norm()))


def run_stack(stack, z, mask):
    for blk in stack.blocks:
        z = z + checkpoint(blk, z, mask, use_reentrant=False)
    return z


def gradient_audit(n=256, c=32, depth=48, b=32, rank=16, steps=40):
    g = family_a(n, seed=1)
    lay = build_layout(g, "planar_2d_spectral", b=b)
    plan = leaf_plan(g, lay, eta=1.0)
    gen = PairGenerator(g, seed=5, noise=1e-3)
    z0 = torch.stack([gen.channel(0, i) for i in range(c)], -1)
    z0 = z0 / z0.std()
    target = torch.stack([gen.channel(1, i) for i in range(c)], -1)
    target = target / target.std()
    zp, mask = TriangleStack.to_leaf_order(z0, lay)
    tp, _ = TriangleStack.to_leaf_order(target, lay)
    base = TriangleStack(depth, c, c, seed=1)
    for blk in base.blocks:  # small residual branches for a trainable deep stack
        with torch.no_grad():
            blk.z.weight.mul_(0.1)
    models = {"dense": copy.deepcopy(base), "h2": copy.deepcopy(base)}
    configure_all(models["dense"], "dense", None, 0, "cpu")
    configure_all(models["h2"], "h2", plan, rank, "cpu")
    grads = {}
    for name, m in models.items():
        m.zero_grad()
        loss = ((run_stack(m, zp, mask) - tp) ** 2 * mask[..., None]).mean()
        loss.backward()
        grads[name] = [torch.cat([p.grad.flatten() for p in blk.parameters()]) for blk in m.blocks]
    cos = [float(torch.nn.functional.cosine_similarity(a, b, dim=0)) for a, b in zip(grads["h2"], grads["dense"])]
    gn = {k: [float(x.norm()) for x in v] for k, v in grads.items()}
    finite = all(bool(torch.isfinite(x).all()) for v in grads.values() for x in v)
    curves = {}
    for name, m in models.items():
        opt = torch.optim.Adam(m.parameters(), lr=1e-3)
        hist = []
        for step in range(steps):
            opt.zero_grad()
            loss = ((run_stack(m, zp, mask) - tp) ** 2 * mask[..., None]).mean()
            loss.backward()
            opt.step()
            hist.append(float(loss))
        curves[name] = hist
        print(name, "loss", hist[0], "->", hist[-1], flush=True)
    # evaluate the h2-trained weights under the exact dense contraction
    m = copy.deepcopy(models["h2"])
    configure_all(m, "dense", None, 0, "cpu")
    with torch.no_grad():
        cross = float(((run_stack(m, zp, mask) - tp) ** 2 * mask[..., None]).mean())
    return dict(n=n, c=c, depth=depth, rank=rank, far_fraction=plan.far_fraction, grad_cosine=cos, grad_norm=gn,
                all_finite=finite, train_loss=curves, h2_trained_dense_eval=cross)


def main():
    torch.set_num_threads(8)
    torch.manual_seed(0)
    res = dict(forward=forward_audit())
    (ROOT / "results" / "exp4_deep_stack_stability.json").write_text(json.dumps(res, indent=1))
    res["gradient"] = gradient_audit()
    (ROOT / "results" / "exp4_deep_stack_stability.json").write_text(json.dumps(res, indent=1))
    print("min grad cosine", min(res["gradient"]["grad_cosine"]))


if __name__ == "__main__":
    main()
