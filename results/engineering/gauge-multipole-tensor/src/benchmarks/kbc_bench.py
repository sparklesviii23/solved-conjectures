"""Locked KBC-Net benchmarks A, B, C, D.

  ab         one model, one seed, one process (Benchmarks A and B)      results/kbc_ab.json
  ab-all     KBC-Full seeds 0, 1, 2, then the five ablations (seed 0), each in its own process
  scaling    Benchmark C, N = 256 .. 32,768                              results/kbc_scaling.json
  falsifier  Benchmark D: the 10D rank-12 target of falsifier_bench      results/kbc_falsifier.json

Run:  python -m benchmarks.kbc_bench ab-all --budget 600
      python -m benchmarks.kbc_bench scaling
      python -m benchmarks.kbc_bench falsifier --budget 300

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
from gmt import guard
from kbc import criteria as Cr
from kbc.data import prepare, preprocess
from kbc.model import KBCNet, n_params, variant
from kbc.train import condensate_quality, evaluate, predict, summarize, train

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
CKPT = ROOT / "checkpoints"
NS = (256, 512, 1024, 2048, 4096, 8192, 16384, 32768)


def save_json(p: Path, key: str, value) -> None:
    res = json.loads(p.read_text()) if p.exists() else {}
    res[key] = value
    p.write_text(json.dumps(res, indent=1))


def splits():
    return {s: [e for e in D.load(s) if e["check"]["valid"]] for s in ("train", "val", "test")}


def say(m):
    print(m, flush=True)


# --------------------------------------------------------------------------- A / B
def run_ab(name: str, seed: int, budget: float):
    guard.install()
    mx.random.seed(seed)
    model = KBCNet(variant(name))
    sp = splits()
    tr, va, te = ([prepare(e, model.cfg) for e in sp[s]] for s in ("train", "val", "test"))
    say(f"== {name} seed {seed}: {n_params(model):,} parameters, budget {budget:.0f} s")
    t0 = time.time()
    info = train(model, tr, va, budget, seed=seed, log=say)
    CKPT.mkdir(exist_ok=True)
    model.eval()
    model.save_weights(str(CKPT / f"{name}_seed{seed}.safetensors"))
    evaluate(model, te[:3] + [b for b in te if b.N == max(D.SIZES)][:2])                 # warm-up
    rows = evaluate(model, te)
    quality = [condensate_quality(predict(model, b)[1], b.ex) for b in te]
    big = [b for b in te if b.N == max(D.SIZES)][0]
    mx.clear_cache()
    mx.reset_peak_memory()
    predict(model, big)
    edges = sum(q["edges"] for q in quality)
    res = dict(name=name, seed=seed, params=n_params(model), train=info, test=summarize(rows), rows=rows,
               peak_infer_mb_N256=mx.get_peak_memory() / 2 ** 20, wall_s=time.time() - t0,
               condensate=dict(edges_per_structure=edges / len(quality),
                               precision=sum(q["hits"] for q in quality) / edges if edges else None,
                               contact_pair_recall=float(np.mean([q["recall"] for q in quality]))),
               guard_peaks=guard.peaks(), date=time.strftime("%Y-%m-%d"))
    s = res["test"]["all"]
    say(f"   test: rmsd {s['rmsd']:.2f}  agreement {s['agreement']:.3f}  overlap {100 * s['overlap']:.3f}%  "
        f"contacts {s['contacts']:.2f}  latency {s['latency_ms']:.0f} ms  epochs {info['epochs']:.1f}")
    save_json(RES / "kbc_ab.json", f"{name}/seed{seed}", res)


def jobs():
    return [("KBC-Full", s) for s in Cr.SEEDS] + [(v, 0) for v in Cr.ABLATIONS]


def run_all(budget: float, only=None):
    for name, seed in jobs():
        if only and name not in only:
            continue
        r = subprocess.run([sys.executable, "-m", "benchmarks.kbc_bench", "ab", "--name", name, "--seed", str(seed),
                            "--budget", str(budget)])
        if r.returncode != 0:
            say(f"FAILED {name} seed {seed} exit {r.returncode}")


# --------------------------------------------------------------------------- C
def footprint(N, C=64, slots=80):
    """Pre-launch estimate of the chunked forward pass: about nine support tensors plus fixed work buffers."""
    return 9.0 * N * slots * C * 4 + 0.6 * 2 ** 30


def scaling_inputs(N, seed=0):
    rng = np.random.default_rng([77, N, seed])
    topo = D.make_topology(N, rng)
    return D.node_features(topo), D.ensemble(topo, 0, rng), topo["chords"]


def timed(fn, reps):
    fn()
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter()
        fn()
        ts.append((time.perf_counter() - t0) * 1e3)
    return float(np.median(ts))


def fit(xs, ys):
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])


def run_scaling(ns):
    guard.install()
    mx.random.seed(0)
    model = KBCNet(variant("KBC-Full"))
    ck = CKPT / "KBC-Full_seed0.safetensors"
    model.load_weights(str(ck))
    model.eval()
    out = dict(_meta=dict(weights=ck.name, L=model.cfg.L, C=model.cfg.C, p=model.cfg.p), rows=[])
    for N in ns:
        feats, M, chords = scaling_inputs(N)
        reps = 5 if N <= 8192 else 3
        row = dict(N=N, prep_ms=timed(lambda: preprocess(feats, M, chords, model.cfg), reps))
        inp = preprocess(feats, M, chords, model.cfg)
        for label, lean in (("default", None), ("chunked", True)):
            use_lean = N > 2048 if lean is None else lean
            if label == "default" and use_lean:
                continue
            row[f"{label}_est_gb"] = guard.check_footprint(footprint(N), f"KBC-Net N = {N}")

            def fwd():
                o = model(inp, lean=use_lean)
                mx.eval(o["X"])
                guard.finite(o["X"], o["dP"], o["dE"], what=f"KBC N={N}")
            mx.clear_cache()
            ms = timed(fwd, reps)
            mx.clear_cache()
            mx.reset_peak_memory()
            fwd()
            row[label] = dict(ms=ms, peak_mb=mx.get_peak_memory() / 2 ** 20)
        row.setdefault("default", row["chunked"])
        mx.clear_cache()
        out["rows"].append(row)
        say(row)
        big = [r for r in out["rows"] if r["N"] >= Cr.FIT_N_MIN]
        if len(big) > 1:
            Ns = [r["N"] for r in big]
            out["fits"] = dict(time_alpha=fit(Ns, [r["chunked"]["ms"] for r in big]),
                               mem_beta=fit(Ns, [r["chunked"]["peak_mb"] for r in big]),
                               prep_alpha=fit(Ns, [r["prep_ms"] for r in big]),
                               total_alpha=fit(Ns, [r["chunked"]["ms"] + r["prep_ms"] for r in big]),
                               n_min=Cr.FIT_N_MIN)
        out["_meta"]["guard_peaks"] = guard.peaks()
        (RES / "kbc_scaling.json").write_text(json.dumps(out, indent=1))
    say(out.get("fits"))


# --------------------------------------------------------------------------- D
def run_falsifier(budget: float):
    from benchmarks import falsifier_bench as FB
    guard.install()
    mx.random.seed(0)
    model = KBCNet(variant("KBC-Full"))
    tr, va, te = ([prepare(e, model.cfg) for e in FB.split(s)] for s in ("train", "val", "test"))
    say(f"== KBC-Full falsifier: {n_params(model):,} parameters, budget {budget:.0f} s")
    info = train(model, tr, va, budget, log=say)
    model.eval()
    rows, stages = [], []
    for b in te:
        rec = []
        Xp, o = predict(model, b, record=rec)
        Dt = D.dmat(b.ex["X"])
        D3 = D.dmat(Xp)
        piv = np.array(o["sup"].piv)
        rows.append(dict(N=b.N, dist=FB.rel(D3, Dt), sq=FB.rel(D3 ** 2, Dt ** 2),
                         operator_dist=FB.rel(np.array(o["dP"], np.float64), Dt[:, piv])))
        stages.append([FB.rel(D.dmat(np.array(X, np.float64)), Dt) for X in rec])
    keys = ("dist", "sq", "operator_dist")
    T = model.cfg.T_sm
    res = dict(params=n_params(model), train=info, rows=rows,
               test={k: float(np.mean([x[k] for x in rows])) for k in keys},
               test_by_N={str(N): {k: float(np.mean([x[k] for x in rows if x["N"] == N])) for k in keys}
                          for N in FB.SIZES},
               stages=dict(labels=["spectral", "scale"] + [str(t + 1) for t in range(T)] + ["separate"],
                           rel_dist=np.mean(stages, 0).tolist(), rel_dist_sd=np.std(stages, 0).tolist()),
               budget_s=budget, guard_peaks=guard.peaks())
    say(res["test"])
    # The target has no marked pairs. Recovery is undefined.
    for point in info["curve"]:
        assert np.isnan(point["val_contacts"])
        point["val_contacts"] = None
    (RES / "kbc_falsifier.json").write_text(json.dumps({"KBC-Full": res}, allow_nan=False, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["ab", "ab-all", "scaling", "falsifier"])
    ap.add_argument("--name", default="KBC-Full")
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
