"""Print the markdown tables used in RESULTS.md from results/*.json."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

RES = Path(__file__).resolve().parents[1] / "results"


def load(name):
    p = RES / name
    if not p.exists():
        return None
    res = json.loads(p.read_text())
    extra = RES / name.replace(".json", "_n8192.json")
    if name.startswith("exp3_") and extra.exists():  # measured N = 8192 point; slopes stay 512-4096 fits
        res["rows"] += json.loads(extra.read_text())["rows"]
    return res


def local_slope(ns, ts, lo=2048, hi=4096):
    d = dict(zip(ns, ts))
    if lo not in d or hi not in d:
        return float("nan")
    return float(np.log(d[hi] / d[lo]) / np.log(hi / lo))


def exp3():
    print("### EXP 3 latency (ms, C_h = 128) and working memory\n")
    for dev in ("cpu", "mps", "mlx"):
        res = load(f"exp3_{dev}.json")
        if not res:
            continue
        rows = res["rows"]
        ns = sorted({r["n"] for r in rows})
        dense_key = "dense" if dev != "mlx" else "dense_fp32"
        dense = {r["n"]: r for r in rows if r["method"] == dense_key}
        print(f"**{dev.upper()}**\n")
        print("| method | " + " | ".join(f"N={n}" for n in ns) + " | slope 512-4096 | slope 2048-4096 |")
        print("|---|" + "---|" * (len(ns) + 2))
        for m in sorted({(r["method"], r["rank"]) for r in rows}, key=lambda m: (not m[0].startswith("dense"), m)):
            sel = {r["n"]: r for r in rows if (r["method"], r["rank"]) == m}
            name = m[0] if m[1] == 0 else f"{m[0]} r={m[1]}"
            cells = []
            for n in ns:
                ms = sel[n]["ms"]
                sp = dense[n]["ms"] / ms
                cells.append(f"{ms:,.1f}" + ("" if m[0].startswith("dense") else f" ({sp:.2f}x)"))
            s_all = res["slopes"].get(f"{m[0]}_r{m[1]}", float("nan"))
            s_loc = local_slope(ns, [sel[n]["ms"] for n in ns])
            print(f"| {name} | " + " | ".join(cells) + f" | {s_all:.2f} | {s_loc:.2f} |")
        print("\n(x) = dense time / method time; > 1 means faster than dense.\n")
        print("| method | " + " | ".join(f"N={n}" for n in ns) + " |")
        print("|---|" + "---|" * len(ns))
        for m in sorted({(r["method"], r["rank"]) for r in rows}, key=lambda m: (not m[0].startswith("dense"), m)):
            sel = {r["n"]: r for r in rows if (r["method"], r["rank"]) == m}
            name = m[0] if m[1] == 0 else f"{m[0]} r={m[1]}"
            print(f"| {name} MB/ch | " + " | ".join(f"{sel[n]['work_mb_per_ch']:.1f}" for n in ns) + " |")
        print()
        geo = {r["n"]: r for r in rows if r["method"] == dense_key}
        print("| N | far fraction | mean near degree | max near degree |")
        print("|---|---|---|---|")
        for n in ns:
            g = geo[n]
            print(f"| {n} | {g['far_fraction']:.3f} | {g['mean_near_degree']:.2f} | {g['max_near_degree']} |")
        print()


def crossover():
    print("### Crossover estimates (2048-4096 local slopes)\n")
    print("| device | method | t/t_dense at 4096 | slope dense | slope method | predicted N* | measured t/t_dense at 8192 |")
    print("|---|---|---|---|---|---|---|")
    for dev in ("cpu", "mps", "mlx"):
        res = load(f"exp3_{dev}.json")
        if not res:
            continue
        rows = res["rows"]
        dk = "dense" if dev != "mlx" else "dense_fp32"
        d = {r["n"]: r["ms"] for r in rows if r["method"] == dk}
        sd = local_slope(sorted(d), [d[n] for n in sorted(d)])
        for m in sorted({(r["method"], r["rank"]) for r in rows if not r["method"].startswith("dense")}):
            t = {r["n"]: r["ms"] for r in rows if (r["method"], r["rank"]) == m}
            sm = local_slope(sorted(t), [t[n] for n in sorted(t)])
            ratio = t[4096] / d[4096]
            nstar = 4096 * ratio ** (1 / (sd - sm)) if sd > sm else float("inf")
            meas = f"{t[8192] / d[8192]:.2f}" if 8192 in t and 8192 in d else "-"
            print(f"| {dev} | {m[0]} r={m[1]} | {ratio:.2f} | {sd:.2f} | {sm:.2f} | {nstar:,.0f} | {meas} |")
    print()


def exp1():
    rows = load("exp1_spectral_audit.json")
    if not rows:
        return
    print("### EXP 1 spectral audit (N = 1024, b = 64): 1 - E_r (energy missed), far fraction\n")
    print("| family | kind | ordering | far frac | off-diag 1-E4 | 1-E8 | 1-E16 | far-row 1-E8 | far-row 1-E16 |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        o, f = r["offdiag_energy"], r["far_row_energy"]
        fr = lambda x: "-" if x is None or np.isnan(x) else f"{max(1 - x, 0):.1e}"  # noqa: E731
        print(f"| {r['family']} | {r['kind']} | {r['ordering']} | {r['far_fraction']:.3f} | {fr(o['4'])} | {fr(o['8'])} | "
              f"{fr(o['16'])} | {fr(f['8'])} | {fr(f['16'])} |")
    print()


def exp2():
    rows = load("exp2_accuracy_vs_rank.json")
    if not rows:
        return
    print("### EXP 2 relative Frobenius error (spectral in brackets), b = 64, eta = 1\n")
    print("| family | ordering | far frac | flop ratio r=8 | r=2 | r=4 | r=8 | r=16 | r=32 |")
    print("|---|---|---|---|---|---|---|---|---|")
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay"):
        for o in ("planar_2d_spectral", "linear_1d", "random"):
            sel = {r["rank"]: r for r in rows if r["sweep"] == "main" and r["family"] == fam and r["ordering"] == o
                   and r["b"] == 64 and r["eta"] == 1.0}
            if not sel:
                continue
            print(f"| {fam} | {o} | {sel[2]['far_fraction']:.3f} | {sel[8]['flop_ratio']:.3f} | " +
                  " | ".join("exact (no far field)" if sel[r]["rel_fro"] == 0 else
                             f"{sel[r]['rel_fro']:.1e} [{sel[r]['rel_spec']:.1e}]" for r in (2, 4, 8, 16, 32)) + " |")
    print("\n**Admissibility and block size (2D spectral, r = 8)**\n")
    print("| family | b | eta | far frac | rel Fro | flop ratio |")
    print("|---|---|---|---|---|---|")
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay"):
        for b in (32, 64):
            for eta in (0.8, 1.0, 1.5, 2.0):
                r = [x for x in rows if x["sweep"] == "main" and x["family"] == fam and x["ordering"] == "planar_2d_spectral"
                     and x["b"] == b and x["eta"] == eta and x["rank"] == 8]
                if r:
                    r = r[0]
                    print(f"| {fam} | {b} | {eta} | {r['far_fraction']:.3f} | {r['rel_fro']:.1e} | {r['flop_ratio']:.3f} |")
    print("\n**Matched compression: lowest error at r = 8 among (b, eta) settings with far fraction >= 0.6**\n")
    print("| family | ordering | best rel Fro | its far frac | (b, eta) |")
    print("|---|---|---|---|---|")
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay"):
        for o in ("planar_2d_spectral", "linear_1d"):
            c = [x for x in rows if x["sweep"] == "main" and x["family"] == fam and x["ordering"] == o
                 and x["rank"] == 8 and x["far_fraction"] >= 0.6]
            if c:
                best = min(c, key=lambda x: x["rel_fro"])
                print(f"| {fam} | {o} | {best['rel_fro']:.1e} | {best['far_fraction']:.3f} | ({best['b']}, {best['eta']}) |")
            else:
                print(f"| {fam} | {o} | no setting reaches 0.6 | - | - |")
    print("\n**Sketch / basis variants (2D spectral, b = 64, eta = 1), rel Fro**\n")
    print("| family | r | sketch | basis=svd q=0 | svd q=1 | qr q=0 | qr q=1 |")
    print("|---|---|---|---|---|---|---|")
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay"):
        for rk in (4, 8, 16):
            for sk in ("gaussian", "rademacher", "srht"):
                v = {(x["basis"], x["power_iters"]): x["rel_fro"] for x in rows if x["sweep"] == "variant"
                     and x["family"] == fam and x["rank"] == rk and x["sketch"] == sk}
                if v:
                    print(f"| {fam} | {rk} | {sk} | " + " | ".join(f"{v[k]:.1e}" for k in
                                                                     (("svd", 0), ("svd", 1), ("qr", 0), ("qr", 1))) + " |")
    print("\n**Hierarchical tree (b = 32, eta = 1), rel Fro**\n")
    print("| family | ordering | mode | blocks | C_sp | r=2 | r=4 | r=8 | r=16 | r=32 |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay"):
        for o in ("planar_2d_spectral", "linear_1d"):
            for mode in ("htree_h_dense", "htree_hh"):
                sel = {x["rank"]: x for x in rows if x["sweep"] == mode and x["family"] == fam and x["ordering"] == o}
                if sel:
                    s0 = sel[2]
                    print(f"| {fam} | {o} | {mode} | {s0['tree_blocks']} | {s0['tree_csp']} | " +
                          " | ".join(f"{sel[r]['rel_fro']:.1e}" for r in (2, 4, 8, 16, 32)) + " |")
    print()


def exp4():
    res = load("exp4_deep_stack_stability.json")
    if not res:
        return
    f = res["forward"]
    print("### EXP 4 deep stack\n")
    print(f"N = {f['n']}, C = {f['c']}, depth {f['depth']}, b = {f['b']}, far fraction {f['far_fraction']:.3f}\n")
    print("| schedule | drift at block 1 | block 12 | block 24 | block 48 | max local error |")
    print("|---|---|---|---|---|---|")
    for k, v in f["drift"].items():
        loc = max(f["local"][k]) if k in f["local"] else float("nan")
        print(f"| {k} | {v[0]:.2e} | {v[11]:.2e} | {v[23]:.2e} | {v[-1]:.2e} | {loc:.2e} |")
    sched = f["schedule"]
    print(f"\nadaptive schedule (0 = dense): {sched}\n")
    if "gradient" in res:
        g = res["gradient"]
        print(f"gradient audit: N = {g['n']}, C = {g['c']}, depth {g['depth']}, r = {g['rank']}, far fraction "
              f"{g['far_fraction']:.3f}; all finite: {g['all_finite']}; 1 - cosine max {1 - min(g['grad_cosine']):.1e}, "
              f"median {1 - np.median(g['grad_cosine']):.1e}; grad-norm ratio h2/dense median "
              f"{np.median(np.array(g['grad_norm']['h2']) / np.array(g['grad_norm']['dense'])):.4f}\n")
        print(f"training: dense loss {g['train_loss']['dense'][0]:.5f} -> {g['train_loss']['dense'][-1]:.5f}; "
              f"h2 loss {g['train_loss']['h2'][0]:.5f} -> {g['train_loss']['h2'][-1]:.5f}; "
              f"h2-trained weights evaluated with dense contraction: {g['h2_trained_dense_eval']:.5f}\n")


if __name__ == "__main__":
    exp1()
    exp2()
    exp3()
    crossover()
    exp4()
