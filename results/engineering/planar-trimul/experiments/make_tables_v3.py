"""Markdown tables for RESULTS_V3.md."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

RES = Path(__file__).resolve().parents[1] / "results"


def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else None


def audit():
    a = load("v3_v2_memory_audit.json")
    v = load("v3_memory_audit_v3.json")
    if not a:
        return
    print("### Phase 0: v2 block memory audit (fp16, r = 8, C = 128, b = 64)\n")
    print("| N | block peak | resident near | resident far core | bases | live a, b | live y | contraction scratch | allocator cache after block |")
    print("|---|---|---|---|---|---|---|---|---|")
    for rec in a:
        d = rec["decomposition"]
        print(f"| {rec['n']} | {d['peak_gb']:.2f} | {d['near_gb']:.3f} | {d['core_gb']:.3f} | {d['bases_gb']:.3f} | "
              f"{d['live_a_b_gb']:.2f} | {d['live_y_gb']:.2f} | {d['contraction_scratch_gb']:.2f} | {d['cache_after_block_gb']:.2f} |")
    print("\nPer-step trace (GB): " + "; ".join(
        f"N={rec['n']}: " + ", ".join(f"{s['step']} peak {s['peak_gb']:.2f} / cache {s['cache_gb']:.2f}" for s in rec["steps"])
        for rec in a) + "\n")
    if v:
        print("| v3 (same settings, p = 16, G = 8) | block peak | resident state | live y | allocator cache |")
        print("|---|---|---|---|---|")
        for rec in v:
            print(f"| N = {rec['n']} | {rec['peak_gb']:.2f} | {rec['state_gb']:.3f} | {rec['live_gb']:.3f} | {rec['cache_gb']:.2f} |")
        print()


def ablation():
    rows = load("v3_ablation.json")
    if not rows:
        return
    print("### EXP 8: 48-block drift (N = 512, C = 128, b = 32) and one-block latency (N = 2048, fp16, b = 64)\n")
    print("**Grid, family A, cross-fiber bases every block**\n")
    print("| G | r | p | drift | latency ms | kappa max | kappa median | guard pivots |")
    print("|---|---|---|---|---|---|---|---|")
    for x in sorted([x for x in rows if x["design"] == "grid"], key=lambda x: (x["G"], x["r"], x["p"])):
        print(f"| {x['G']} | {x['r']} | {x['p']} | {100 * x['drift']:.2f}% | {x['latency_ms_2048']:.0f} | "
              f"{x['kappa_max']:.2f} | {x['kappa_median']:.2f} | {x['guard_added']} |")
    print("\n**Refresh modes (G = 8)**\n")
    print("| family | r | p | static_basis | bug_every_2 | bug_fiber | hybrid_exact_4 |")
    print("|---|---|---|---|---|---|---|")
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay"):
        for r, p in ((8, 12), (16, 24)):
            cells = []
            for m in ("static_basis", "bug_every_2", "bug_fiber", "hybrid_exact_4"):
                v = [x for x in rows if x["G"] == 8 and x["family"] == fam and x["r"] == r and x["p"] == p and x["mode"] == m]
                cells.append(f"{100 * v[0]['drift']:.2f}% ({v[0]['latency_ms_2048']:.0f} ms)" if v else "-")
            print(f"| {fam} | {r} | {p} | " + " | ".join(cells) + " |")
    print("\n**Configurations run on all three families (bug_fiber)**\n")
    cfgs = {}
    for x in rows:
        if x["mode"] == "bug_fiber":
            cfgs.setdefault((x["G"], x["r"], x["p"]), {})[x["family"]] = x
    print("| G | r | p | A | B | C | max | latency ms |")
    print("|---|---|---|---|---|---|---|---|")
    for k, v in sorted(cfgs.items(), key=lambda kv: next(iter(kv[1].values()))["latency_ms_2048"]):
        if len(v) == 3:
            d = [v[f]["drift"] for f in ("A_outerplanar", "B_genus1", "C_delaunay")]
            print(f"| {k[0]} | {k[1]} | {k[2]} | " + " | ".join(f"{100 * x:.2f}%" for x in d) +
                  f" | {100 * max(d):.2f}% | {next(iter(v.values()))['latency_ms_2048']:.0f} |")
    print()


def bench():
    rows = load("v3_benchmark.json")
    if not rows:
        return
    ns = sorted({r["n"] for r in rows})
    meths = ["dense_fp32", "dense_fp16", "v2_r8", "v3_accurate", "v3_fast", "native_r8"]
    print("### EXP 9: one full block (C = 128, b = 64, family A), latency ms / peak GB\n")
    print("| method | " + " | ".join(f"N={n}" for n in ns) + " |")
    print("|---|" + "---|" * len(ns))
    by = {(r["method"], r["n"]): r for r in rows}
    for m in meths:
        cells = []
        for n in ns:
            r = by.get((m, n))
            if r is None or "skipped" in r:
                cells.append("skipped" if r is not None else "-")
                continue
            fin = "" if r.get("finite", True) else " NONFINITE"
            cells.append(f"{r['ms']:,.0f} ms / {r['peak_gb']:.2f} GB{fin}")
        print(f"| {m} | " + " | ".join(cells) + " |")
    print("| dense fp16 lower bound | " + " | ".join(f"{by.get(('v3_fast', n), {}).get('dense_lower_bound_gb_fp16', float('nan')):.2f} GB" for n in ns) + " |\n")
    print("| ratio | " + " | ".join(f"N={n}" for n in ns) + " |")
    print("|---|" + "---|" * len(ns))
    for m in ("v3_accurate", "v3_fast", "native_r8"):
        cells = []
        for n in ns:
            r, d, v2 = by.get((m, n)), by.get(("dense_fp16", n)), by.get(("v2_r8", n))
            v2 = v2 if v2 and "skipped" not in v2 else None
            if r is None or "skipped" in r:
                cells.append("-")
                continue
            parts = []
            if d:
                parts.append(f"{d['ms'] / r['ms']:.2f}x speed, {r['peak_gb'] / d['peak_gb']:.2f}x mem vs dense")
            else:
                parts.append(f"{r['peak_gb'] / r['dense_lower_bound_gb_fp16']:.3f}x mem vs dense LB")
            if v2:
                parts.append(f"{v2['ms'] / r['ms']:.1f}x speed, {r['peak_gb'] / v2['peak_gb']:.2f}x mem vs v2")
            cells.append("; ".join(parts))
        print(f"| {m} | " + " | ".join(cells) + " |")
    print()
    st = load("v3_stack48.json")
    if st:
        print("**48-block stacks (fp16, end to end incl. compression)**\n")
        print("| N | method | G, r, p | seconds | compress s | peak GB | guard max GB (incl. cache) | finite |")
        print("|---|---|---|---|---|---|---|---|")
        for r in st:
            print(f"| {r['n']} | {r['method']} | {r['G']}, {r['r']}, {r['p']} | {r['seconds']:.1f} | {r['compress_s']:.1f} | "
                  f"{r['peak_gb']:.2f} | {r['guard_max_gb']:.2f} | {r['finite']} |")
        print()
    bd = load("v3_breakdown.json")
    if bd:
        print("**Stage breakdown (ms per block, fp16)**\n")
        for r in bd:
            print("- " + ", ".join(f"{k} = {v:.1f}" if isinstance(v, float) else f"{k} = {v}" for k, v in r.items()))
        print()


if __name__ == "__main__":
    audit()
    ablation()
    bench()
