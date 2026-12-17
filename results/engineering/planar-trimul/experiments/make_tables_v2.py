"""Markdown tables for RESULTS_V2.md."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

RES = Path(__file__).resolve().parents[1] / "results"


def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else None


def fmt(x, nd=1):
    return "-" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{x:,.{nd}f}"


def bench():
    rows = load("exp5_bench.json")
    if not rows:
        return
    print("### EXP 5: one full block (C = 128, family A, dual-tree order)\n")
    for tag in ("fp32", "fp16"):
        for b in (64, 32):
            ns = sorted({r["n"] for r in rows if r["dtype"] == tag and r["b"] == b})
            if not ns:
                continue
            print(f"**{tag}, b = {b}**: latency ms (x = dense / method) and peak footprint GB\n")
            print("| method | " + " | ".join(f"N={n}" for n in ns) + " |")
            print("|---|" + "---|" * len(ns))
            dense = {r["n"]: r for r in rows if r["dtype"] == tag and r["method"] == "dense"}
            meths = [("dense", 0), ("v1_flat_h2", 8), ("v1_flat_h2", 16), ("persistent", 8), ("persistent", 16)]
            for m, rk in meths:
                sel = {r["n"]: r for r in rows if r["dtype"] == tag and r["b"] == b and r["method"] == m and r["rank"] == rk}
                if m != "persistent" and b != 64:
                    continue
                if not sel:
                    continue
                cells = []
                for n in ns:
                    r = sel.get(n)
                    if r is None or not np.isfinite(r.get("ms", np.nan)):
                        cells.append("skipped" if r is not None else "-")
                        continue
                    sp = ""
                    if m != "dense" and n in dense and np.isfinite(dense[n].get("ms", np.nan)):
                        sp = f" ({dense[n]['ms'] / r['ms']:.2f}x)"
                    cells.append(f"{r['ms']:,.0f}{sp}")
                print(f"| {m} r={rk} ms | " + " | ".join(cells) + " |")
            for m, rk in meths:
                sel = {r["n"]: r for r in rows if r["dtype"] == tag and r["b"] == b and r["method"] == m and r["rank"] == rk}
                if (m != "persistent" and b != 64) or not sel:
                    continue
                cells = []
                for n in ns:
                    r = sel.get(n)
                    if r is None or not np.isfinite(r.get("peak_mb", np.nan)):
                        cells.append("-")
                        continue
                    ratio = ""
                    if m == "persistent":
                        d = dense.get(n)
                        if d is not None and np.isfinite(d.get("peak_mb", np.nan)):
                            ratio = f" ({r['peak_mb'] / d['peak_mb']:.2f}x)"
                        else:
                            ratio = f" ({r['peak_mb'] / r['dense_lower_bound_mb']:.2f}x LB)"
                    cells.append(f"{r['peak_mb'] / 1024:.2f}{ratio}")
                print(f"| {m} r={rk} GB | " + " | ".join(cells) + " |")
            lb = {r["n"]: r["dense_lower_bound_mb"] for r in rows if r["dtype"] == tag and r["b"] == b}
            print("| dense lower bound GB | " + " | ".join(f"{lb[n] / 1024:.2f}" for n in ns) + " |\n")
    print("(x) after a latency: dense time / method time. (x) after a footprint: persistent / dense measured; "
          "'LB' = persistent / dense lower bound where dense could not run.\n")


def stack():
    rows = load("exp5_stack48.json")
    if not rows:
        return
    print("### EXP 5: 48-block stacks (seconds, end to end; persistent includes compression)\n")
    print("| N | dtype | dense | persistent r=16 | ratio |")
    print("|---|---|---|---|---|")
    for n, tag in sorted({(r["n"], r["dtype"]) for r in rows}):
        d = next((r for r in rows if r["n"] == n and r["dtype"] == tag and r["method"] == "dense"), None)
        p = next((r for r in rows if r["n"] == n and r["dtype"] == tag and r["method"] == "persistent"), None)
        ds = d["seconds"] if d else float("nan")
        ps = p["seconds"] if p else float("nan")
        print(f"| {n} | {tag} | {fmt(ds)} | {fmt(ps)} (compress {fmt(p['compress_s'] if p else None)}) | "
              f"{(ds / ps if d and p else float('nan')):.2f} |")
    print()


def drift():
    rows = load("exp5_drift.json")
    if not rows:
        return
    print("### EXP 5: 48-block drift vs the PyTorch float32 dense stack (N = 512, C = 128)\n")
    print("| family | order | far | r | dtype | block 1 | 12 | 24 | 36 | 48 |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        d = dict(r["drift"])
        print(f"| {r['family']} | {r['ordering']} | {r['far_fraction']:.2f} | {r['rank']} | {r['dtype']} | " +
              " | ".join(f"{d[l]:.2e}" for l in (0, 11, 23, 35, 47)) + " |")
    print()


def dualtree():
    res = load("exp6_dualtree_scaling.json")
    if not res:
        return
    print("### EXP 6: partition scaling\n")
    print("| family | order | N | far | near max | near mean | tree blocks | C_sp | A_H B^T s | H x H flops |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for r in res["rows"]:
        print(f"| {r['family']} | {r['ordering']} | {r['n']} | {r['far_fraction']:.3f} | {r['near_max']} | "
              f"{r['near_mean']:.2f} | {r['tree_blocks']} | {r['tree_csp']} | {r['htree_s']:.3f} | "
              f"{r.get('hh_flops', float('nan')):.3g} |")
    print("\n| family / order | A_H B^T slope 512-8192 | 2048-8192 | H x H op-count slope 512-4096 | block-count slope |")
    print("|---|---|---|---|---|")
    for k, s in res["summary"].items():
        print(f"| {k} | {s['htree_wall_slope_512_8192']:.2f} | {s['htree_wall_slope_2048_8192']:.2f} | "
              f"{s['hh_flop_slope_512_4096']:.2f} | {s['blocks_slope']:.2f} |")
    print("\n**Accuracy at N = 1024 (b = 64, eta = 1), relative Frobenius error**\n")
    print("| family | layout | N_pad | far | near max/mean | r=4 | r=8 | r=16 |")
    print("|---|---|---|---|---|---|---|---|")
    for a in res["accuracy"]:
        e = a["rel_fro"]
        print(f"| {a['family']} | {a['layout']} | {a['n_pad']} | {a['far_fraction']:.3f} | {a['near_max']}/"
              f"{a['near_mean']:.2f} | {e['4']:.1e} | {e['8']:.1e} | {e['16']:.1e} |")
    print()


if __name__ == "__main__":
    dualtree()
    drift()
    bench()
    stack()
