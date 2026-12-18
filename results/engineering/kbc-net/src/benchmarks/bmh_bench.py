"""BMH-Net benchmarks on the locked GMT-Net v1 splits.

  ab        Benchmarks A and B: one model and seed per process (600 s training, same loss and optimiser
            rules as v1). Results: results/bmh_ab.json, key "<name>/seed<k>".
  ab-all    runs `ab` in a fresh subprocess for BMH-Full seeds 0, 1, 2 and the five ablations (seed 0).
  scaling   Benchmark C: forward latency, preprocessing latency and peak memory for N = 256 .. 32,768.
            Results: results/bmh_scaling.json. The v1 rows (GMT-Net, Dense) stay in results/gmt_scaling.json.
  falsifier Benchmark D: the 10D rank-12 target of falsifier_bench (same splits, 300 s).
            Results: results/bmh_falsifier.json. Floors and Dense rows stay in results/falsifier.json.

Run:  python -m benchmarks.bmh_bench ab-all --budget 600
      python -m benchmarks.bmh_bench scaling
      python -m benchmarks.bmh_bench falsifier --budget 300

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import mlx.core as mx
import numpy as np

from benchmarks import data as D
from bmh import criteria as Cr
from bmh.data import prepare, preprocess
from bmh.model import BMHNet, VARIANTS, n_params, variant
from bmh.resolvent import coupling_inputs
from bmh.train import evaluate, predict, summarize, train
from gmt import guard

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
CKPT = ROOT / "checkpoints"
NS = (256, 512, 1024, 2048, 4096, 8192, 16384, 32768)


def load_json(p: Path) -> dict:
    return json.loads(p.read_text()) if p.exists() else {}


def save_json(p: Path, key: str, value) -> None:
    res = load_json(p)
    res[key] = value
    p.write_text(json.dumps(res, indent=1))


def splits():
    return {s: [e for e in D.load(s) if e["check"]["valid"]] for s in ("train", "val", "test")}


# --------------------------------------------------------------------------- A / B
def run_ab(name: str, seed: int, budget: float):
    guard.install()
    mx.random.seed(seed)
    model = BMHNet(variant(name))
    sp = splits()
    tr, va, te = ([prepare(e, model.cfg) for e in sp[s]] for s in ("train", "val", "test"))
    print(f"== {name} seed {seed}: {n_params(model):,} parameters, budget {budget:.0f} s", flush=True)
    t0 = time.time()
    info = train(model, tr, va, budget, seed=seed, log=lambda m: print(m, flush=True))
    CKPT.mkdir(exist_ok=True)
    model.save_weights(str(CKPT / f"{name}_seed{seed}.safetensors"))
    evaluate(model, te[:3])                                            # warm-up
    rows = evaluate(model, te)
    big = [b for b in te if b.N == max(D.SIZES)][0]
    mx.reset_peak_memory()
    predict(model, big)
    peak_inf = mx.get_peak_memory() / 2 ** 20
    res = dict(name=name, seed=seed, params=n_params(model), train=info, test=summarize(rows), rows=rows,
               peak_infer_mb_N256=peak_inf, wall_s=time.time() - t0, guard_peaks=guard.peaks(),
               geo_rounds_max=max(b.geo_rounds for b in tr + va + te), date=time.strftime("%Y-%m-%d"))
    s = res["test"]["all"]
    print(f"   test: rmsd {s['rmsd']:.2f}  best-of-K {s['oracle_rmsd']:.2f}  agreement {s['agreement']:.3f}  "
          f"overlap {100 * s['overlap']:.3f}%  contacts {s['contacts']:.2f}  latency {s['latency_ms']:.0f} ms  "
          f"epochs {info['epochs']:.1f}", flush=True)
    save_json(RES / "bmh_ab.json", f"{name}/seed{seed}", res)
    print("guard peaks", guard.peaks(), flush=True)


def jobs():
    return [("BMH-Full", s) for s in Cr.SEEDS] + [(v, 0) for v in VARIANTS if v != "BMH-Full"]


def run_all(budget: float, only=None):
    for name, seed in jobs():
        if only and name not in only:
            continue
        cmd = [sys.executable, "-m", "benchmarks.bmh_bench", "ab", "--name", name, "--seed", str(seed),
               "--budget", str(budget)]
        r = subprocess.run(cmd)
        if r.returncode != 0:
            print(f"FAILED {name} seed {seed} exit {r.returncode}", flush=True)


# --------------------------------------------------------------------------- C
def fiber_chunk(N, K=8):
    return max(1, min(K, 32768 // N))


def footprint(N, kc, d=120, d_f=32, deg=48):
    per_fiber = N * (deg * (2 * d_f + 30) * 4 * 4 + 3000 * 4 * 6)
    return kc * per_fiber + N * d * 4 * 40 + 4 * D.S_ENS * N * D.C_M * 4 * 4


def scaling_inputs(N, seed=0):
    rng = np.random.default_rng([77, N, seed])
    topo = D.make_topology(N, rng)
    return D.node_features(topo), D.ensemble(topo, 0, rng), topo["chords"]


def load_checkpoint(model, path):
    """Load saved weights by path. Module.load_weights reads the numeric funnel keys ("funnel.2") as list
    indices, but the funnel is a dict with string keys, so each weight is set at its exact path instead."""
    params = model.parameters()
    for key, value in mx.load(str(path)).items():
        node, parts = params, key.split(".")
        for part in parts[:-1]:
            node = node[int(part)] if isinstance(node, list) else node[part]
        last = int(parts[-1]) if isinstance(node, list) else parts[-1]
        assert node[last].shape == value.shape, key
        node[last] = value
    model.update(params)


def run_scaling(ns):
    guard.install()
    mx.random.seed(0)
    model = BMHNet(variant("BMH-Full"))
    ck = CKPT / "BMH-Full_seed0.safetensors"
    if ck.exists():
        load_checkpoint(model, ck)
    out = dict(_meta=dict(weights=ck.name if ck.exists() else "init", K=model.cfg.K, L=len(model.cfg.schedule)),
               rows=[])
    for N in ns:
        feats, M, chords = scaling_inputs(N)
        # preprocessing: E_corr alone (Bose filter + Woodbury + GPU top-k) and the full preprocessing
        ch = mx.array(np.asarray(chords, np.int32).reshape(-1, 2))
        Mm = mx.array(M)
        from bmh.data import arrays
        for rep in range(2):                                           # first pass warms the kernels
            t0 = time.perf_counter()
            c = coupling_inputs(Mm, ch)
            mx.eval(*arrays(c))
            t_corr = time.perf_counter() - t0
        for rep in range(2):
            t0 = time.perf_counter()
            inp, rounds = preprocess(feats, M, chords, model.cfg)
            t_prep = time.perf_counter() - t0
        row = dict(N=N, corr_ms=t_corr * 1e3, prep_ms=t_prep * 1e3, geo_rounds=rounds)
        for label, kc in (("default", fiber_chunk(N)), ("fixed", 1)):
            est = footprint(N, kc)
            guard.check_footprint(est, f"BMH-Net N = {N}, chunk {kc}")
            model.set_fiber_chunk(kc if kc < model.cfg.K else None)

            def fwd():
                o = model(inp)
                mx.eval(o["X"], o["energy"])
                guard.finite(o["X"], o["energy"], what=f"BMH N={N}")
                return o
            fwd()
            ts = []
            peak = 0.0
            for _ in range(3 if N <= 8192 else 2):
                mx.reset_peak_memory()
                t0 = time.perf_counter()
                fwd()
                ts.append(time.perf_counter() - t0)
                peak = max(peak, mx.get_peak_memory() / 2 ** 20)
            row[label] = dict(fiber_chunk=kc, ms=float(np.median(ts)) * 1e3, peak_mb=peak, est_gb=est / 2 ** 30)
            mx.clear_cache()
        out["rows"].append(row)
        print(row, flush=True)
        out["_meta"]["guard_peaks"] = guard.peaks()
        (RES / "bmh_scaling.json").write_text(json.dumps(out, indent=1))
    big = [r for r in out["rows"] if r["N"] >= Cr.FIT_N_MIN]

    def fit(xs, ys):
        return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])
    if len(big) > 1:
        Ns = [r["N"] for r in big]
        out["fits"] = dict(time_alpha=fit(Ns, [r["default"]["ms"] for r in big]),
                           time_alpha_fixed_chunk=fit(Ns, [r["fixed"]["ms"] for r in big]),
                           mem_beta_fixed_chunk=fit(Ns, [r["fixed"]["peak_mb"] for r in big]),
                           mem_beta_default=fit(Ns, [r["default"]["peak_mb"] for r in big]),
                           corr_alpha=fit(Ns, [r["corr_ms"] for r in big]),
                           prep_alpha=fit(Ns, [r["prep_ms"] for r in big]), n_min=Cr.FIT_N_MIN)
    out["_meta"]["guard_peaks"] = guard.peaks()
    (RES / "bmh_scaling.json").write_text(json.dumps(out, indent=1))
    print("fits", out.get("fits"), flush=True)


# --------------------------------------------------------------------------- D
def run_falsifier(budget: float):
    from benchmarks import falsifier_bench as FB
    guard.install()
    mx.random.seed(0)
    model = BMHNet(variant("BMH-Full"))
    tr, va, te = ([prepare(e, model.cfg) for e in FB.split(s)] for s in ("train", "val", "test"))
    print(f"== BMH-Full falsifier: {n_params(model):,} parameters, budget {budget:.0f} s", flush=True)
    info = train(model, tr, va, budget, log=lambda m: print(m, flush=True))
    rows, blocks = [], []
    for b in te:
        Xp, _ = predict(model, b)
        Dt = D.dmat(b.ex["X"])
        D3 = D.dmat(Xp)
        rows.append(dict(N=b.N, dist=FB.rel(D3, Dt), sq=FB.rel(D3 ** 2, Dt ** 2)))
        rec = []
        o = model(b.inp, record=rec)
        k = int(mx.argmin(o["energy"]).item())
        blocks.append([FB.rel(D.dmat(np.array(X[k], np.float64)), Dt) for X in rec])
    res = dict(params=n_params(model), train=info, rows=rows,
               test={k: float(np.mean([x[k] for x in rows])) for k in ("dist", "sq")},
               test_by_N={str(N): {k: float(np.mean([x[k] for x in rows if x["N"] == N])) for k in ("dist", "sq")}
                          for N in FB.SIZES},
               blocks=dict(labels=["init"] + [str(i) for i in range(len(blocks[0]) - 1)],
                           dims=[None] + list(model.cfg.schedule), rel_dist=np.mean(blocks, 0).tolist(),
                           rel_dist_sd=np.std(blocks, 0).tolist()),
               budget_s=budget, guard_peaks=guard.peaks())
    print("  ", res["test"], flush=True)
    (RES / "bmh_falsifier.json").write_text(json.dumps({"BMH-Full": res}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["ab", "ab-all", "scaling", "falsifier"])
    ap.add_argument("--name", default="BMH-Full")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--budget", type=float, default=None)
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--ns", nargs="*", type=int, default=list(NS))
    a = ap.parse_args()
    if a.cmd == "ab":
        run_ab(a.name, a.seed, a.budget or 600.0)
    elif a.cmd == "ab-all":
        run_all(a.budget or 600.0, a.only)
    elif a.cmd == "scaling":
        run_scaling(a.ns)
    else:
        run_falsifier(a.budget or 300.0)


if __name__ == "__main__":
    main()
