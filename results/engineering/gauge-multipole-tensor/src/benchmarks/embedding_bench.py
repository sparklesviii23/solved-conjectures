"""Benchmarks A and B: ambiguous 3D curve embedding, dense pair tensor vs GMT-Net and 4 ablations.

Every model gets the same inputs (node features, chord graph, ensemble M), the same locked splits,
a matched parameter budget (dense c_z = 64, L = 6) and the same wall-clock training budget.
Results: results/bench_ab.json; weights: data/ckpt_<name>.safetensors.

Run:  python -m benchmarks.embedding_bench --budget 600

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import mlx.core as mx
import numpy as np

from baselines.dense_pair_tensor import DenseConfig, DensePairTensor
from benchmarks import data as D
from benchmarks.train import evaluate, predict, prepare, summarize, train
from gmt import annealing as an
from gmt import guard
from gmt.model import GMTNet, n_params, variant

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "bench_ab.json"
VARIANTS = ["Dense", "GMT-Full", "GMT-3DOnly", "GMT-NoEnsemble", "GMT-NoMultipole", "GMT-SingleFiber"]
DENSE = dict(c_z=64, L=6, heads=4)


def build(name):
    mx.random.seed(0)
    if name == "Dense":
        return DensePairTensor(DenseConfig(**DENSE))
    return GMTNet(variant(name))


def trajectory(model, batches):
    """Per block (init, 0..7): extra-dimension ratio and RMSD of the leading-3 projection, selected fiber."""
    ext, rms = [], []
    for b in batches:
        rec = []
        out = model(b.feats, b.M if model.cfg.use_ensemble else None, b.se, record=rec)
        k = int(mx.argmin(out["energy"]).item())
        e_row, r_row = [], []
        for X in rec:
            Xk = X[k:k + 1]
            e_row.append(float(an.extra_dim_ratio(Xk)[0]))
            Y = np.array(an.project(Xk, 3)[0], np.float64) if Xk.shape[-1] > 3 else np.array(Xk[0], np.float64)
            r_row.append(D.kabsch_rmsd(Y, b.ex["X"]))
        ext.append(e_row)
        rms.append(r_row)
    return dict(labels=["init"] + [str(i) for i in range(len(ext[0]) - 1)], dims=[None] + list(model.cfg.schedule),
                extra_ratio=np.mean(ext, 0).tolist(), extra_ratio_sd=np.std(ext, 0).tolist(),
                rmsd=np.mean(rms, 0).tolist(), rmsd_sd=np.std(rms, 0).tolist())


def run(name, budget, splits, log):
    model = build(name)
    use_ens = getattr(getattr(model, "cfg", None), "use_ensemble", True)
    tr, va, te = ([prepare(e, use_ensemble=use_ens) for e in splits[s]] for s in ("train", "val", "test"))
    if name == "Dense":
        est = DensePairTensor.footprint_bytes(max(D.SIZES), DENSE["c_z"], train=True, L=DENSE["L"])
        guard.check_footprint(est, "dense training at N = 256")
    log(f"== {name}: {n_params(model):,} parameters, budget {budget:.0f} s")
    info = train(model, tr, va, budget, log=log)
    model.save_weights(str(ROOT / "data" / f"ckpt_{name}.safetensors"))
    evaluate(model, te[:3])                                   # warm-up
    rows = evaluate(model, te)
    big = [b for b in te if b.N == max(D.SIZES)][0]
    mx.reset_peak_memory()
    predict(model, big)
    peak_inf = mx.get_peak_memory() / 2 ** 20
    res = dict(params=n_params(model), train=info, test=summarize(rows), rows=rows, peak_infer_mb_N256=peak_inf)
    if name in ("GMT-Full", "GMT-3DOnly"):
        res["trajectory"] = trajectory(model, te)
    s = res["test"]["all"]
    log(f"   test: rmsd {s['rmsd']:.2f}  agreement {s['agreement']:.3f}  overlap {100 * s['overlap']:.3f}%  "
        f"contacts {s['contacts']:.2f}  latency {s['latency_ms']:.0f} ms  epochs {info['epochs']:.1f}")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=600.0)
    ap.add_argument("--only", nargs="*", default=VARIANTS)
    a = ap.parse_args()
    guard.install()
    splits = {s: [e for e in D.load(s) if e["check"]["valid"]] for s in ("train", "val", "test")}
    res = json.loads(OUT.read_text()) if OUT.exists() else {}
    res["_meta"] = dict(budget_s=a.budget, dense=DENSE, splits={k: len(v) for k, v in splits.items()},
                        dropped_invalid={s: sum(1 for e in D.load(s) if not e["check"]["valid"]) for s in splits},
                        sizes=list(D.SIZES), date=time.strftime("%Y-%m-%d"))
    for name in a.only:
        t0 = time.time()
        res[name] = run(name, a.budget, splits, lambda m: print(m, flush=True))
        res[name]["wall_s"] = time.time() - t0
        res["_meta"]["guard_peaks"] = guard.peaks()
        OUT.write_text(json.dumps(res, indent=1))
    print("guard peaks", guard.peaks())


if __name__ == "__main__":
    main()
