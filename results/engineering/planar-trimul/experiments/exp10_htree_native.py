"""EXP 10: (a) nested H^2-tree storage of the far cores vs flat cores; (b) native skeleton block
deviation from the dense block (reference only: the native block is a different model).

(a) N in {2048, 4096, 8192}, family A, b = 64, fp16 state, G = 8, r = 8: bytes, number of stored
    blocks, relative reconstruction error of the leaf cores, build time.
(b) N = 512, C = 128, 48 blocks, family A: relative deviation of the native block's state from the
    PyTorch dense stack, next to v3 at the same rank.
"""
from __future__ import annotations

import gc
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
import memguard  # noqa: E402

GUARD = memguard.install(10.5)
import mlx.core as mx  # noqa: E402

mx.set_cache_limit(2 ** 30)
from exp5_persistent_metal_bench import Source  # noqa: E402
from graph_families import PairGenerator, family_a  # noqa: E402
from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.grouped_htree import build_htree  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.native_skeleton import NativeSkeleton  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams  # noqa: E402
from planar_trimul.v3_engine import V3Engine  # noqa: E402

C = 128


def htree_rows():
    rows = []
    for n in (2048, 4096, 8192):
        g = family_a(n, 0)
        lay = build_layout(g, "dual_tree", b=64)
        plan = leaf_plan(g, lay, 1.0)
        eng = V3Engine(lay, plan.far.numpy(), rank=8, p=16, groups=8, dtype=mx.float16)
        st = eng.compress(Source(g, lay).rows, C)
        core = np.array(st.core)
        fp = eng.base.st.far_pairs
        t0 = time.perf_counter()
        ht = build_htree(core, fp, eng.m, 8)
        tb = time.perf_counter() - t0
        rec = ht.to_flat(fp)
        rows.append(dict(n=n, flat_mb=core.nbytes / 2 ** 20, htree_mb=ht.nbytes() / 2 ** 20, flat_blocks=len(fp),
                         htree_blocks=len(ht.blocks), rel_err=float(np.linalg.norm(rec - core) / np.linalg.norm(core)),
                         build_s=tb, near_mb=st.near.nbytes / 2 ** 20))
        print(rows[-1], flush=True)
        del eng, st, core, ht, rec
        gc.collect()
        mx.clear_cache()
    return rows


def native_rows():
    g = family_a(512, 0)
    lay = build_layout(g, "dual_tree", b=32)
    plan = leaf_plan(g, lay, 1.0)
    gen = PairGenerator(g, seed=4, noise=1e-3)
    z0 = torch.stack([gen.channel(0, i) for i in range(C)], -1)
    z0 = z0 / z0.std()
    stack = TriangleStack(48, C, C, seed=0)
    zp, mask = TriangleStack.to_leaf_order(z0, lay)
    with torch.no_grad():
        ref = stack(zp, mask).numpy()
    real = lay.perm < lay.n
    R = np.ix_(real, real)
    params = [BlockParams.from_torch(blk) for blk in stack.blocks]
    rows = []
    for name, cls, kw in (("native_r8", NativeSkeleton, dict(rank=8, p=8, groups=8)),
                          ("native_r16", NativeSkeleton, dict(rank=16, p=16, groups=8)),
                          ("v3_r16_p24", V3Engine, dict(rank=16, p=24, groups=8))):
        eng = cls(lay, plan.far.numpy(), **kw)
        st = eng.run(eng.compress_dense(zp.numpy()), params)
        out = np.array(eng.decompress(st).astype(mx.float32))
        rows.append(dict(method=name, deviation_from_dense=float(np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R]))))
        print(rows[-1], flush=True)
    return rows


if __name__ == "__main__":
    res = dict(native=native_rows(), htree=htree_rows(), guard_max_gb=None)
    res["guard_max_gb"] = GUARD.max_seen_gb
    (ROOT / "results" / "v3_htree_native.json").write_text(json.dumps(res, indent=1))
