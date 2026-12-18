"""Write RESULTS.md from the JSON files in results/.

Every number in RESULTS.md comes from results/*.json or from the run logs. The pass criteria are
constants in this file; they are fixed before the measured values are read.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"

# --------------------------------------------------------------------------- pass criteria
NLOGN_ALPHA_MAX = 1.20   # log-log slope of N log N over N = 2,048 ... 32,768 is about 1.11
LINEAR_BETA_MAX = 1.10   # O(N) memory
CUBIC_ALPHA_MIN = 2.70   # dense pair tensor is O(N^3)
NEAR_FLOOR_RATIO = 1.25  # falsifier: distance error within 25 % of the best 3D fit
RESOLUTION = 0.03        # agreement differences below this are inside the eval-to-eval fluctuation of one run
MODELS = ["Dense", "GMT-Full", "GMT-3DOnly", "GMT-NoEnsemble", "GMT-NoMultipole", "GMT-SingleFiber"]
ABLATIONS = {"GMT-3DOnly": "dimensional annealing (R¹⁶ → R³)",
             "GMT-NoEnsemble": "associative ensemble coupling and E_corr edges",
             "GMT-NoMultipole": "multipole field and k-NN proximity edges",
             "GMT-SingleFiber": "K = 8 fiber ensemble with energy selection"}


def load(name, sub=None):
    p = RES / (f"{sub}/{name}" if sub else name)
    return json.loads(p.read_text()) if p.exists() else None


def verdict(ok):
    return "**PASS**" if ok else "**FAIL**"


def f(x, nd=3):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    if isinstance(x, int):
        return f"{x:,}"
    if x != 0 and (abs(x) < 1e-3 or abs(x) >= 1e5):
        return f"{x:.2e}"
    return f"{x:.{nd}f}"


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def run1_tests():
    """Test means of the first (unbounded-update) run, parsed from its log."""
    p = RES / "log_bench_ab_run1_unbounded.txt"
    if not p.exists():
        return []
    out, name = [], None
    for line in p.read_text().splitlines():
        m = re.match(r"== (\S+):", line)
        if m:
            name = m.group(1)
        m = re.search(r"test: rmsd ([\d.]+)\s+agreement ([\d.]+)\s+overlap ([\d.]+)%", line)
        if m and name:
            out.append((name, float(m.group(1)), float(m.group(2)), float(m.group(3)), "completed"))
        if "AssertionError" in line and name:
            out.append((name, None, None, None, "stopped: non-finite loss or gradient"))
    return out


def fit_slope(xs, ys):
    lx, ly = [math.log(x) for x in xs], [math.log(y) for y in ys]
    mx_, my_ = sum(lx) / len(lx), sum(ly) / len(ly)
    return sum((a - mx_) * (b - my_) for a, b in zip(lx, ly)) / sum((a - mx_) ** 2 for a in lx)


def main():
    inv, ab, fal, sc = load("invariants.json"), load("bench_ab.json"), load("falsifier.json"), load("gmt_scaling.json")
    ab2 = load("bench_ab.json", "run2_unmatched_init")
    L, V = [], []   # document lines, verdict rows

    # ------------------------------------------------------------------ invariants
    i1, i2, i3 = inv["1_se3_equivariance"], inv["2_cayley_menger"], inv["3_associative_coupling"]
    par = {k: v for k, v in inv.items() if k.startswith("4_")}
    g5 = {k: v for k, v in inv.items() if k.startswith("5_")}
    V.append(("I1", "SE(3) equivariance of the full network", f"error < {f(i1['threshold'])}",
              f(i1["rel_error"]), verdict(i1["rel_error"] < i1["threshold"])))
    ok2 = i2["sigma6_over_sigma1"] < i2["threshold"] and i2["triangle_violations"] == 0
    V.append(("I2", "Cayley–Menger: output is a 3D Euclidean distance matrix",
              f"σ₆/σ₁ < {f(i2['threshold'])}, 0 triangle violations",
              f"{f(i2['sigma6_over_sigma1'])}; {i2['triangle_violations']} of {i2['triples']:,}", verdict(ok2)))
    V.append(("I3", "Associative coupling Mᵀ(W(MV)) = (MᵀWM)V", f"error < {f(i3['threshold'])}",
              f(i3["rel_error_fp32"]), verdict(i3["rel_error_fp32"] < i3["threshold"])))
    worst = max(max(v["rel_l2_phi"], v["rel_l2_grad"]) for v in par.values())
    thr4 = next(iter(par.values()))["threshold"]
    V.append(("I4", "Multipole field parity with direct summation, N = 512 and 1,024",
              f"relative L2 < {f(thr4)}", f"worst {f(worst)}", verdict(worst < thr4)))
    ok5 = all(not v["non_finite"] and not v["zero"] for v in g5.values())
    V.append(("I5", "Finite, non-zero gradient for every parameter", "0 non-finite, 0 zero",
              ", ".join(f"{k[12:]}: {v['parameters']} tensors" for k, v in g5.items()), verdict(ok5)))

    # ------------------------------------------------------------------ benchmark A
    m = {n: ab[n] for n in MODELS if n in ab}
    d, g = m["Dense"]["test"]["all"], m["GMT-Full"]["test"]["all"]
    pd, pg = m["Dense"]["params"], m["GMT-Full"]["params"]
    V.append(("A1", "GMT-Full Kabsch RMSD below Dense (matched parameters and wall clock)", "RMSD_GMT < RMSD_Dense",
              f"{f(g['rmsd'], 2)} vs {f(d['rmsd'], 2)}", verdict(g["rmsd"] < d["rmsd"])))
    V.append(("A2", "GMT-Full distance agreement above Dense", "agr_GMT > agr_Dense",
              f"{f(g['agreement'])} vs {f(d['agreement'])}", verdict(g["agreement"] > d["agreement"])))
    V.append(("A3", "GMT-Full overlap rate below Dense", "overlap_GMT < overlap_Dense",
              f"{f(100 * g['overlap'], 2)} % vs {f(100 * d['overlap'], 2)} %", verdict(g["overlap"] < d["overlap"])))
    l256g, l256d = m["GMT-Full"]["test"]["256"]["latency_ms"], m["Dense"]["test"]["256"]["latency_ms"]
    V.append(("A4", "GMT-Full inference latency below Dense at N = 256", "t_GMT < t_Dense",
              f"{f(l256g, 1)} ms vs {f(l256d, 1)} ms", verdict(l256g < l256d)))
    eg, ed = m["GMT-Full"]["train"]["epoch_seconds"], m["Dense"]["train"]["epoch_seconds"]
    V.append(("A5", "GMT-Full time per epoch below Dense", "t_GMT < t_Dense",
              f"{f(eg, 1)} s vs {f(ed, 1)} s", verdict(eg < ed)))
    rg, rd = m["GMT-Full"]["train"]["peak_train_mb"], m["Dense"]["train"]["peak_train_mb"]
    V.append(("A6", "GMT-Full peak training memory below Dense", "peak_GMT < peak_Dense",
              f"{f(rg / 1024, 2)} GB vs {f(rd / 1024, 2)} GB", verdict(rg < rd)))

    # ------------------------------------------------------------------ benchmark B
    for n, what in ABLATIONS.items():
        if n not in m:
            continue
        a = m[n]["test"]["all"]
        dlt = g["agreement"] - a["agreement"]
        note = f"; Δ {f(dlt)} < {RESOLUTION}: not resolved" if abs(dlt) < RESOLUTION else ""
        V.append(("B", f"Removing the {what} lowers accuracy", "agr_Full > agr_ablation",
                  f"{f(g['agreement'])} vs {f(a['agreement'])} ({n}){note}", verdict(dlt > 0)))

    # ------------------------------------------------------------------ trajectory
    tf, t3 = m["GMT-Full"].get("trajectory"), m["GMT-3DOnly"].get("trajectory")
    if tf and t3:
        V.append(("T", "Annealing: GMT-Full final leading-3 RMSD below GMT-3DOnly", "RMSD_Full < RMSD_3DOnly",
                  f"{f(tf['rmsd'][-1], 2)} vs {f(t3['rmsd'][-1], 2)}", verdict(tf["rmsd"][-1] < t3["rmsd"][-1])))

    # ------------------------------------------------------------------ benchmark C
    fits = sc["fits"]
    a_g, a_d, a_f = fits["gmt_time_alpha_N_ge_2048"], fits["dense_time_alpha_N_ge_512"], fits["fmm_time_alpha_N_ge_2048"]
    b_g = fits["gmt_mem_beta_N_ge_2048"]
    fixed = [x for x in sc["gmt"] if x["fiber_chunk"] == max(y["fiber_chunk"] for y in sc["gmt"]) and x["N"] >= 1024]
    b_fix = fit_slope([x["N"] for x in fixed], [x["peak_mb"] for x in fixed]) if len(fixed) >= 2 else None
    a_fix = fit_slope([x["N"] for x in fixed], [x["ms"] for x in fixed]) if len(fixed) >= 2 else None
    V.append(("C1", "GMT-Net forward time is O(N log N)", f"α ≤ {NLOGN_ALPHA_MAX} for N ≥ 2,048",
              f"α = {f(a_g, 2)}", verdict(a_g <= NLOGN_ALPHA_MAX)))
    V.append(("C2", "Multipole field alone is O(N log N)", f"α ≤ {NLOGN_ALPHA_MAX} for N ≥ 2,048",
              f"α = {f(a_f, 2)}", verdict(a_f <= NLOGN_ALPHA_MAX)))
    V.append(("C3", "GMT-Net peak memory is O(N) at a fixed fiber chunk", f"β ≤ {LINEAR_BETA_MAX}",
              f"β = {f(b_fix, 2)} (N = {fixed[0]['N']:,}–{fixed[-1]['N']:,}); β = {f(b_g, 2)} with chunking",
              verdict(b_fix is not None and b_fix <= LINEAR_BETA_MAX)))
    V.append(("C4", "Dense baseline time is cubic", f"α ≥ {CUBIC_ALPHA_MIN} for N ≥ 512",
              f"α = {f(a_d, 2)}", verdict(a_d >= CUBIC_ALPHA_MIN)))
    sk_rows = [x for x in sc["gmt"] if x["corr_method"] == "sketch"]
    a_sk = fit_slope([x["N"] for x in sk_rows], [x["corr_ms"] for x in sk_rows]) if len(sk_rows) >= 2 else None
    nmax_g = max(x["N"] for x in sc["gmt"])
    nmax_d = max(x["N"] for x in sc["dense"] if not x.get("skipped"))
    V.append(("C5", "GMT-Net runs at N = 32,768 inside the memory guard", "completes, finite output",
              f"largest N: GMT {nmax_g:,}, Dense {nmax_d:,}", verdict(nmax_g >= 32768)))

    # ------------------------------------------------------------------ benchmark D
    fl = fal["floors"]
    gd, dd = fal["GMT-Full"]["test"], fal["Dense"]["test"]
    V.append(("D1", "Falsifier consistency: GMT-Full squared-distance error is at or above the rank-5 floor",
              "err_sq ≥ Eckart–Young floor", f"{f(gd['sq'])} ≥ {f(fl['rigorous_sq_floor'])}",
              verdict(gd["sq"] >= fl["rigorous_sq_floor"])))
    V.append(("D2", "Falsifier: GMT-Full comes near the best 3D fit of a rank-12 10D target",
              f"err ≤ {NEAR_FLOOR_RATIO} × SMACOF", f"{f(gd['dist'])} vs {f(fl['smacof_dist'])} "
              f"(ratio {f(gd['dist'] / fl['smacof_dist'], 2)})", verdict(gd["dist"] <= NEAR_FLOOR_RATIO * fl["smacof_dist"])))
    V.append(("D3", "Falsifier: GMT-Full beats Dense (after MDS) on the 10D target", "err_GMT < err_Dense-MDS",
              f"{f(gd['dist'])} vs {f(dd['dist'])}", verdict(gd["dist"] < dd["dist"])))

    # ================================================================== document
    meta = ab["_meta"]
    L += ["# GMT-Net: measured results", "",
          "Vlad-Andrei Pomirleanu. © 2026 Vlad-Andrei Pomirleanu.", "",
          f"Hardware: one Apple M4 Pro, 24 GB unified memory, MLX. Date of the benchmark files: {meta.get('date', 'n/a')}.",
          "This file is generated by `src/benchmarks/make_report.py` from `results/*.json`. "
          "Do not edit the numbers by hand.", "",
          "## 1. Verdicts", "",
          "The pass criteria are fixed in `make_report.py` before the measured values are read. "
          "A FAIL is a measured result. It is not removed or re-tuned.", "",
          table(["ID", "Hypothesis", "Criterion", "Measured", "Verdict"], V), "",
          f"Totals: {sum('PASS' in r[-1] for r in V)} PASS, {sum('FAIL' in r[-1] for r in V)} FAIL.", ""]

    L += ["## 2. Operator equations", "",
          "- Kernel: G(r) = (|r|² + ε²)^(−1/2), ε = " + f(par[next(iter(par))]["eps"], 1) + ".",
          "- Field on vertex i: φ_i = Σ_{j≠i} q_j G(x_i − x_j); force −∇φ_i. "
          "Far cell pairs use Cartesian multipoles to order p = 2 and M2L to order-2 local expansions.",
          "- Multipole acceptance: (r_A + r_B) < θ |c_A − c_B|, θ = " + f(par[next(iter(par))]["theta"], 2) +
          f", leaf size {par[next(iter(par))]['n_leaf']}. Leaf pairs that fail the test are summed directly.",
          "- Coupling: C(V) = Mᵀ (W (M V)) / S, cost O(S N c_m r). The S × S product MᵀM is never formed.",
          "- Annealing: fiber dimension D_l = 16, 16, 8, 8, 4, 4, 3, 3; projection onto leading principal axes at "
          "each drop; R_cool = Σ_{l=2..5} (variance outside the leading 3 axes) / (total variance).",
          "- Frames (blocks 6–7): g_i ← g_i exp(ω_i, u_i), exp = Rodrigues rotation with the SE(3) V(ω) term.",
          "- Training loss (GMT-Net): min_k e_k + 0.1 mean_k e_k + 0.1 CE(−E, argmin_k e_k) + 0.1 R_cool + 0.01 R_rep / N, "
          "with e_k = mean |d̂_ij − d_ij| over valid pairs. Dense: mean |d̂_ij − d_ij|.", ""]

    L += ["## 3. Invariant tests", "",
          table(["Test", "Setting", "Measured", "Threshold"], [
              ["1 SE(3) equivariance", f"N = {i1['N']}, K = {i1['K']}, frame blocks {i1['blocks']}",
               f"{f(i1['rel_error'])}; blocks 6–7 move X by {f(100 * i1['relative_displacement_by_blocks'], 1)} %",
               f(i1["threshold"])],
              ["2 Cayley–Menger", f"N = {i2['N']}", f"σ₆/σ₁ = {f(i2['sigma6_over_sigma1'])}, "
               f"{i2['triangle_violations']} violations in {i2['triples']:,} triples", f(i2["threshold"])],
              ["2 (reference) Dense raw output", f"N = {i2['N']}, untrained",
               f"σ₆/σ₁ = {f(i2['dense_raw_sigma6_over_sigma1'])}, violation rate "
               f"{f(100 * i2['dense_raw_triangle_violation_rate'], 2)} %", "not a test"],
              ["3 Associative coupling", f"N = {i3['N']}, S = {i3['S']}, c_m = {i3['c_m']}",
               f"{f(i3['rel_error_fp32'])} (fp32 vs fp32 dense)", f(i3["threshold"])],
          ] + [[f"4 Field parity, {k[16:].replace('_', ', N = ')}", f"θ = {v['theta']}, p = {v['p']}, "
                f"{v['m2l_pairs']} M2L pairs, direct {f(100 * v['direct_fraction_of_N2'], 1)} % of N²",
                f"φ {f(v['rel_l2_phi'])}, ∇φ {f(v['rel_l2_grad'])}", f(v["threshold"])] for k, v in par.items()]
          + [[f"5 Gradients, {k[12:]}", f"loss {f(v['loss'])}", f"{v['parameters']} tensors, "
              f"{len(v['non_finite'])} non-finite, {len(v['zero'])} zero", "0, 0"] for k, v in g5.items()]), "",
          "Note on test 4: in the ball configurations every cell pair fails the acceptance test at θ = 0.5, so the "
          "field is summed directly (0 M2L pairs). These rows check the direct path only. The chain rows check M2L.", ""]

    L += ["## 4. Benchmark A: ambiguous 3D curves", "",
          f"Data: {meta['splits']['train']} train, {meta['splits']['val']} validation and {meta['splits']['test']} "
          f"test structures over N = {', '.join(str(n) for n in meta['sizes'])} "
          f"({meta['dropped_invalid']['train']} invalid train structures dropped). "
          f"Each model trains for {f(meta['budget_s'], 0)} s wall clock. The best validation checkpoint is tested. "
          f"Parameters: Dense {pd:,}, GMT-Full {pg:,} (difference {f(100 * abs(pd - pg) / pd, 1)} %).", ""]
    rows = []
    for n, v in m.items():
        for N in ["all"] + [str(s) for s in meta["sizes"]]:
            t = v["test"].get(N)
            if t is None:
                continue
            rows.append([n if N == "all" else "", N, f(t["rmsd"], 2), f(t.get("oracle_rmsd"), 2) if n != "Dense" else "–",
                         f(t["agreement"]), f(100 * t["overlap"], 2), f(t["contacts"], 2), f(t["latency_ms"], 1)])
    L += [table(["Model", "N", "RMSD", "best-of-K RMSD", "agreement", "overlap %", "contacts", "latency ms"], rows), "",
          table(["Model", "params", "steps", "epochs", "s / epoch", "best step", "peak train GB", "step ms N=64/128/256"],
                [[n, f(v["params"]), f(v["train"]["steps"]), f(v["train"]["epochs"], 1), f(v["train"]["epoch_seconds"], 1),
                  f(v["train"]["best_step"]), f(v["train"]["peak_train_mb"] / 1024, 2),
                  " / ".join(f(1e3 * v["train"]["mean_step_s"][k], 0) for k in ("64", "128", "256"))]
                 for n, v in m.items()]), "",
          "RMSD is the Kabsch RMSD after O(3) alignment (reflection allowed). Agreement is an lDDT-style score "
          "(cutoff 15, thresholds 0.5, 1, 2, 4). Overlap is the fraction of pairs |i − j| ≥ 2 closer than 1. "
          "Contacts is the fraction of target contacts reproduced. Best-of-K RMSD is the best fiber, not the "
          "selected fiber.", ""]

    L += ["## 5. Benchmark B: ablations", "",
          table(["Variant", "removed component", "params", "RMSD", "Δ RMSD vs Full", "agreement", "Δ agreement"],
                [[n, ABLATIONS.get(n, "none"), f(m[n]["params"]), f(m[n]["test"]["all"]["rmsd"], 2),
                  f(m[n]["test"]["all"]["rmsd"] - g["rmsd"], 2), f(m[n]["test"]["all"]["agreement"]),
                  f(m[n]["test"]["all"]["agreement"] - g["agreement"])]
                 for n in ["GMT-Full"] + list(ABLATIONS) if n in m]), ""]
    if tf and t3:
        L += ["Annealing trajectory (selected fiber, test set means):", "",
              table(["after block", "D_l", "√extra variance, Full", "RMSD lead-3, Full", "RMSD, 3DOnly"],
                    [[lab, dim if dim else "–", f(tf["extra_ratio"][i]), f(tf["rmsd"][i], 2), f(t3["rmsd"][i], 2)]
                     for i, (lab, dim) in enumerate(zip(tf["labels"], tf["dims"]))]), ""]

    gm = sc["gmt"]
    L += ["## 6. Benchmark C: scaling", "",
          "One forward pass with the trained weights. Times exclude the E_corr screening, which is a "
          "preprocessing step and is listed in its own column. GMT-Net processes the K = 8 fibers in chunks "
          "at large N; the chunk size is listed.", "",
          table(["N", "GMT ms", "GMT peak GB", "fiber chunk", "E_corr method", "E_corr ms",
                 "Dense ms", "Dense peak GB", "Dense estimate GB", "Dense lower bound GB"],
                [[f(x["N"]), f(x["ms"], 0), f(x["peak_mb"] / 1024, 2), x["fiber_chunk"], x["corr_method"],
                  f(x["corr_ms"], 0)] + ([f(y["ms"], 0), f(y["peak_mb"] / 1024, 2)] if not y.get("skipped")
                                         else ["not run", "not run"]) + [f(y["est_gb"], 2), f(y["mem_lower_bound_gb"], 3)]
                 for x, y in zip(gm, sc["dense"])]), "",
          table(["N", "tree ms", "field ms", "field peak MB", "direct ms", "direct peak MB", "M2L pairs",
                 "direct % of N²", "relative error"],
                [[f(x["N"]), f(x["tree_ms"], 1), f(x["fmm_ms"], 1), f(x["fmm_peak_mb"], 0),
                  f(x.get("direct_ms"), 1), f(x.get("direct_peak_mb"), 0), f(x["m2l_pairs"]),
                  f(100 * x["direct_fraction"], 1), f(x.get("rel_err"))] for x in sc["field"]]), "",
          "Fitted exponents (least squares on log–log):", "",
          table(["quantity", "range", "exponent"],
                [["GMT-Net time", "N ≥ 2,048", f(a_g, 2)], ["GMT-Net time, fixed chunk",
                  f"N = {fixed[0]['N']:,}–{fixed[-1]['N']:,}", f(a_fix, 2)],
                 ["GMT-Net peak memory", "N ≥ 2,048 (with chunking)", f(b_g, 2)],
                 ["GMT-Net peak memory, fixed chunk", f"N = {fixed[0]['N']:,}–{fixed[-1]['N']:,}", f(b_fix, 2)],
                 ["field (tree + M2L + direct) time", "N ≥ 2,048", f(a_f, 2)],
                 ["direct summation time", "N ≥ 2,048", f(fits["direct_time_alpha_N_ge_2048"], 2)],
                 ["Dense time", "N ≥ 512", f(a_d, 2)], ["Dense peak memory", "N ≥ 512", f(fits["dense_mem_beta_N_ge_512"], 2)]]),
          "", f"Guard peaks in the scaling process: MLX {f(sc['_meta']['guard_peaks']['mlx_peak_gb'], 2)} GB, "
          f"RSS {f(sc['_meta']['guard_peaks']['rss_peak_gb'], 2)} GB (limit 10.5 GB).", ""]

    fb = fal["GMT-Full"]["blocks"]
    L += ["## 7. Benchmark D: 10D rank-12 falsifier", "",
          f"Targets: y ~ N(0, 2.5² I₁₀), N = {', '.join(str(n) for n in fal['_meta']['sizes'])}; "
          f"{fal['_meta']['split']['train']} train, {fal['_meta']['split']['test']} test per N; "
          f"{f(fal['_meta']['budget_s'], 0)} s training per model. The node features carry no geometry. "
          f"The squared-distance matrix has rank {f(fl['rank_sq'], 0)}; a 3D configuration has rank ≤ 5.", "",
          table(["quantity", "relative distance error", "relative squared-distance error"],
                [["Eckart–Young rank-5 floor (rigorous)", "–", f(fl["rigorous_sq_floor"])],
                 ["best 3D fit found (SMACOF)", f(fl["smacof_dist"]), f(fl["smacof_sq"])],
                 ["GMT-Full (3D output)", f(gd["dist"]), f(gd["sq"])],
                 ["Dense after MDS to 3D", f(dd["dist"]), f(dd["sq"])],
                 ["Dense raw N × N output (not a 3D geometry)", f(dd["raw_dist"]), f(dd["raw_sq"])]]), "",
          "GMT-Full distance error after each block (native fiber dimension):", "",
          table(["after block", "D_l", "relative distance error"],
                [[lab, dim if dim else "–", f(fb["rel_dist"][i])] for i, (lab, dim) in enumerate(zip(fb["labels"], fb["dims"]))]),
          "", "The Dense raw output goes below every 3D floor because it is not constrained to a Euclidean "
          "distance matrix (see invariant 2). Any 3D output, from either model, stays at or above the floors.", ""]

    L += ["## 8. Run history", "",
          "Three training runs were made. Sections 1–7 report Dense from run 1, GMT-3DOnly from run 2 and the "
          "other GMT variants from run 3. The code path of each kept result did not change after its run. "
          "The earlier logs and JSON files stay in `results/`.", ""]
    r1 = run1_tests()
    if r1:
        L += ["Run 1 (coordinate updates without bounds, `results/log_bench_ab_run1_unbounded.txt`):", "",
              table(["Model", "RMSD", "agreement", "overlap %", "status"],
                    [[n, f(a, 2), f(b), f(c, 3), s] for n, a, b, c, s in r1]), "",
              "Fix applied after run 1: the strip coordinate update is divided by (1 + d_ij); the frame update is "
              "bounded by tanh; the initial coordinate scale is a fixed constant. The Dense code did not change, "
              "so the run-1 Dense result is kept.", ""]
    if ab2:
        L += ["Run 2 (bounded updates, same per-axis initial scale for every fiber dimension, "
              "`results/run2_unmatched_init/`):", "",
              table(["Model", "RMSD", "agreement", "overlap %"],
                    [[n, f(v["test"]["all"]["rmsd"], 2), f(v["test"]["all"]["agreement"]),
                      f(100 * v["test"]["all"]["overlap"], 2)] for n, v in ab2.items() if n != "_meta" and n != "Dense"]), "",
              "Defect found in run 2: a fiber that starts in R¹⁶ with the same per-axis scale as R³ has a radius of "
              "gyration √(16/3) ≈ 2.3 times larger. GMT-Full started at a test RMSD of "
              f"{f(ab2['GMT-Full']['trajectory']['rmsd'][0], 1)} against {f(ab2['GMT-3DOnly']['trajectory']['rmsd'][0], 1)} "
              "for GMT-3DOnly, and its training loss increased during the run. Fix for run 3: the initial scale is "
              "multiplied by √(3 / D₀), so every schedule starts at the same radius of gyration. GMT-3DOnly (D₀ = 3) "
              "is unchanged by this fix, so its run-2 result is kept.", ""]

    L += ["## 9. Limitations", "",
          "- GMT-Net received two fixes after its results were seen (section 8). The Dense baseline received no "
          "change after run 1. This asymmetry favours GMT-Net.",
          "- The tree is a count-balanced k-d tree that starts from the Morton order. It is not a uniform octree. "
          "Cells split at the median of the widest axis.",
          "- Invariant 4 in ball configurations exercises only the direct path (0 M2L pairs at θ = 0.5).",
          "- The k-NN proximity edges come from a window scan in the tree order. Recall against exact k-NN is "
          "about 0.63–0.66 (measured during development at N = 1,024 and 4,096).",
          "- E_corr exact screening is O(N²) in time (O(block · N) in memory); it runs up to N = 4,096. "
          f"The sketch is used above. Its measured time exponent is {f(a_sk, 2)} for N = {sk_rows[0]['N']:,}–"
          f"{sk_rows[-1]['N']:,} (section 6).",
          "- Timing and peak-memory values change between repeated scaling runs on the same machine. Earlier "
          "scaling runs during development gave GMT-Net time exponents on both sides of 1.2. Criterion C1 "
          "is near its limit; read C1 and C3 with this variation in mind.",
          f"- The ablation verdicts in section 1 use one seed. Validation agreement moves by up to about "
          f"{RESOLUTION} between evaluation points of one run, so the verdicts marked \"not resolved\" are not "
          "evidence for or against that component.",
          "- Peak memory at large N depends on the fiber chunk size. The fixed-chunk exponent in section 6 is the "
          "fair measure of the memory growth.",
          "- The dense baseline uses row-chunked inference and per-block activation checkpointing in training. "
          "Its peak memory is therefore below the naive N² · c_z · L figure.",
          "- Benchmark A uses open curves. Open curves in R³ are not knotted in the topological sense; the term "
          "\"unknotting\" refers to the removal of entanglement and overlap, not to knot type.",
          "- `mx.fast.metal_kernel` is not used. All kernels are MLX operations.",
          "- The PCA bases for projection and for the tree frame are computed without gradient.", ""]

    L += ["## 10. Reproduction", "", "```bash", "./reproduce.sh", "```", "",
          "The script runs the tests, the 6 Benchmark A/B models, the falsifier, the scaling run, the figures "
          "and this report, in that order. Set `PYTHON` to select the interpreter.", ""]

    (ROOT / "RESULTS.md").write_text("\n".join(L))
    print(ROOT / "RESULTS.md")


if __name__ == "__main__":
    main()
