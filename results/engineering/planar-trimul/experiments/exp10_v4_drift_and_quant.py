"""EXP 10 (v4): 48-block drift under rank / fiber / exact-early schedules and resident quantization.

N = 512, C = 128, b = 32, 48 blocks, three families, against the PyTorch float32 dense stack.
Configurations (name -> V4Engine keyword arguments):
  base       G 8, r 16, p 24, s 6                       (v3-accurate)
  r24        G 8, r 24, p 32, s 6
  s12        G 8, r 16, p 24, s 12 (all partners at b = 32, M = 16)
  early8     first 8 blocks exact (r = p = b), then r 16, p 24
  early12    first 12 blocks exact, then r 16, p 24
  early8_r24 first 8 blocks exact, then r 24, p 32
  int8 / int8_had / bf16: resident near blocks int8 (plain / Hadamard-rotated) or bf16 far cores, on r 16
At b = 32 the rank fraction r / b is 0.5-0.75, so these points compress little; RESULTS_V4.md says so.
"""
from __future__ import annotations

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
from exp8_v3_ablation import FAMS, reference  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams  # noqa: E402
from planar_trimul.v4_engine import V4Engine  # noqa: E402

OUT = ROOT / "results" / "v4_drift.json"


def sched(early, r, p, b=32):
    return lambda l: (b, b) if l < early else (r, p)


CONFIGS = {
    "base": dict(rank=16, p=24, groups=8),
    "r24": dict(rank=24, p=32, groups=8),
    "s12": dict(rank=16, p=24, groups=8, s_blocks=12),
    "early8": dict(rank=16, p=24, groups=8, rank_schedule=("sched", 8, 16, 24)),
    "early12": dict(rank=16, p=24, groups=8, rank_schedule=("sched", 12, 16, 24)),
    "early8_r24": dict(rank=24, p=32, groups=8, rank_schedule=("sched", 8, 24, 32)),
    "early12_r24_s12": dict(rank=24, p=32, groups=8, s_blocks=12, rank_schedule=("sched", 12, 24, 32)),
    "int8": dict(rank=16, p=24, groups=8, near_bits=8),
    "int8_had": dict(rank=16, p=24, groups=8, near_bits=8, hadamard_quant=True),
    "bf16_cores": dict(rank=16, p=24, groups=8, core_dtype="bf16"),
    # N = 1024, b = 64 (the block size of the speed benchmarks)
    "b64_r16": dict(rank=16, p=24, groups=8),
    "b64_r24": dict(rank=24, p=36, groups=8),
    "b64_r32": dict(rank=32, p=48, groups=8),
    "b64_early4_r24": dict(rank=24, p=36, groups=8, rank_schedule=("sched", 4, 24, 36)),
    "b64_early8_r24": dict(rank=24, p=36, groups=8, rank_schedule=("sched", 8, 24, 36)),
    "b64_early8_r32": dict(rank=32, p=48, groups=8, rank_schedule=("sched", 8, 32, 48)),
    "b64_r48": dict(rank=48, p=64, groups=8),
}
# v5: factored far cores (rank k) on the accurate schedule; "v5:" entries run on V5Engine
CONFIGS_V5 = {
    "v5_b64_early8_r32": dict(rank=32, p=48, groups=8, rank_schedule=("sched", 8, 32, 48)),
    "v5_b64_early8_r32_k8": dict(rank=32, p=48, groups=8, core_rank=8, rank_schedule=("sched", 8, 32, 48)),
    "v5_b64_early8_r32_k8z": dict(rank=32, p=48, groups=8, core_rank=8, factor_y=False, rank_schedule=("sched", 8, 32, 48)),
    "v5_b64_early8_r32_k2": dict(rank=32, p=48, groups=8, core_rank=2, rank_schedule=("sched", 8, 32, 48)),
    "v5_b64_early8_r32_k4": dict(rank=32, p=48, groups=8, core_rank=4, rank_schedule=("sched", 8, 32, 48)),
    "v5_b64_early8_r32_k4z": dict(rank=32, p=48, groups=8, core_rank=4, factor_y=False, rank_schedule=("sched", 8, 32, 48)),
    "v5_b64_r12_fast": dict(rank=12, p=12, groups=1),
    "v5_b64_r12_fast_q8": dict(rank=12, p=12, groups=1, near_bits=8, core_dtype="bf16"),
    "v4_b64_r12_fast": dict(rank=12, p=12, groups=1),
}


_REF64 = {}


def reference64(fam, n=1024, b=64):
    """Dense float32 PyTorch 48-block reference at N = 1024, b = 64 (C = 128)."""
    if fam not in _REF64:
        from graph_families import PairGenerator
        from planar_trimul import build_layout, leaf_plan
        from planar_trimul.layer import TriangleStack
        make, order = FAMS[fam]
        g = make(n, 0)
        lay = build_layout(g, order, b=b)
        plan = leaf_plan(g, lay, 1.0)
        gen = PairGenerator(g, seed=4, noise=1e-3)
        z0 = torch.stack([gen.channel(0, i) for i in range(128)], -1)
        z0 = z0 / z0.std()
        stack = TriangleStack(48, 128, 128, seed=0)
        zp, mask = TriangleStack.to_leaf_order(z0, lay)
        with torch.no_grad():
            ref = stack(zp, mask).numpy()
        real = lay.perm < lay.n
        _REF64[fam] = (lay, plan, stack, zp, ref, np.ix_(real, real))
    return _REF64[fam]


def run(fam, name):
    lay, plan, stack, zp, ref, R = (reference64 if "b64_" in name else reference)(fam)
    kw = dict(CONFIGS[name] if name in CONFIGS else CONFIGS_V5[name])
    engine = V4Engine
    if name.startswith("v5_"):
        from planar_trimul.v5_engine import V5Engine as engine
    if "rank_schedule" in kw:
        _, e, r, p = kw["rank_schedule"]
        kw["rank_schedule"] = sched(e, r, p, lay.b)
        kw["rank"], kw["p"] = lay.b, lay.b  # start exact
    if kw.get("core_dtype") == "bf16":
        kw["core_dtype"] = mx.bfloat16
    eng = engine(lay, plan.far.numpy(), **kw)
    params = [BlockParams.from_torch(blk) for blk in stack.blocks]
    t0 = time.perf_counter()
    st = eng.run(eng.compress_dense(zp.numpy()), params)
    out = np.array(eng.decompress(st).astype(mx.float32))
    return dict(family=fam, config=name, drift=float(np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R])),
                seconds=time.perf_counter() - t0, finite=bool(np.isfinite(out).all()))


def main():
    rows = json.loads(OUT.read_text()) if OUT.exists() else []
    done = {(r["family"], r["config"]) for r in rows}
    names = list(CONFIGS) + list(CONFIGS_V5) if len(sys.argv) < 2 else sys.argv[1].split(",")
    for name in names:
        for fam in FAMS:
            if (fam, name) in done:
                continue
            row = run(fam, name)
            rows.append(row)
            print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
            OUT.write_text(json.dumps(rows, indent=1))
    print("guard max GB", GUARD.max_seen_gb)


if __name__ == "__main__":
    main()
