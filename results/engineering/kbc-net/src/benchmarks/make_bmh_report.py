"""Generate RESULTS_BMH.md from results/*.json. Every number in the report comes from a result file;
every threshold comes from bmh/criteria.py.

Run:  python -m benchmarks.make_bmh_report

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from gmt.guard import LIMIT_GB
from bmh import criteria as Cr

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
ABLATIONS = ["BMH-NoWoodbury", "BMH-NoBoseSmooth", "BMH-NoSpectralInit", "BMH-NoDilated", "BMH-3DOnly"]



def sentence(text):
    """Capitalise the first letter of a stored note so it reads as a sentence."""
    return text[:1].upper() + text[1:] if text else text


def value_text(v):
    """Development-log values as plain text: numbers, lists and key-value pairs, no JSON quoting."""
    if isinstance(v, dict):
        return "; ".join(f"{k.replace('_', ' ')} {value_text(x)}" for k, x in v.items())
    if isinstance(v, (list, tuple)):
        return ", ".join(value_text(x) for x in v)
    if isinstance(v, float):
        return f"{v:,.4g}" if abs(v) < 1e4 else f"{v:,.0f}"
    return str(v)

def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else {}


def f(x, nd=3):
    if x is None:
        return "n/a"
    if isinstance(x, (int, np.integer)):
        return f"{x:,}"
    ax = abs(x)
    if ax != 0 and (ax < 1e-3 or ax >= 1e5):
        return f"{x:.2e}"
    return f"{x:.{nd}f}"


def pct(x, nd=2):
    return f"{100 * x:.{nd}f}%"


def verdict(ok):
    return "**PASS**" if ok else "**FAIL**"


def mean_sd(v):
    v = np.asarray(v, float)
    return float(v.mean()), float(v.std(ddof=1)) if len(v) > 1 else 0.0


def design():
    from bmh import field as Fd, lsh as Ls, resolvent as Rv, spectral as Sp, strip as St
    from benchmarks import data as Dd
    return dict(N_LANDMARKS=Sp.N_LANDMARKS, BOSE_TERMS=Rv.BOSE_TERMS, betas=", ".join(f"{b:g}" for b in Rv.BETAS),
                LAMBDA_REL=Rv.LAMBDA_REL, K_CORR=Rv.K_CORR, N_PROJ=Rv.N_PROJ, W_PROJ=Rv.W_PROJ, WINDOW=Rv.WINDOW,
                M_T=Fd.M_T, N_FEAT=Fd.N_FEAT, N_PROBES=Ls.N_PROBES, W_SCAN=Ls.W_SCAN, K_NN=Ls.K_NN,
                dil=", ".join(str(d) for d in St.DILATIONS), S0=St.S0, KS=Dd.S_ENS * Dd.C_M,
                kbeta=max(Rv.BETAS) * Rv.BOSE_TERMS, R_FIT=f"{Fd.R_FIT:g}",
                drops=" -> ".join(str(d) for d in dict.fromkeys(__import__("bmh.model", fromlist=["x"]).BMHConfig().schedule)))


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return "\n".join(out)


def main():
    inv = load("bmh_invariants.json")
    ab = load("bmh_ab.json")
    v1 = load("bench_ab.json")
    sc = load("bmh_scaling.json")
    sc1 = load("gmt_scaling.json")
    fa = load("bmh_falsifier.json")
    fa1 = load("falsifier.json")
    dev = load("bmh_dev_log.json")
    lock = (RES / "bmh_code_lock" / "sha256_before_runs.txt")
    tests = (RES / "log_bmh_tests.txt")

    dense, gmt = v1["Dense"], v1["GMT-Full"]
    full = [ab[f"BMH-Full/seed{s}"] for s in Cr.SEEDS if f"BMH-Full/seed{s}" in ab]
    seeds_done = [r["seed"] for r in full]
    s0 = ab.get("BMH-Full/seed0")

    def fm(key, sub="all"):
        return mean_sd([r["test"][sub][key] for r in full])

    def fm_train(key):
        return mean_sd([r["train"][key] for r in full])

    V = []
    # ------------------------------------------------------------------ invariants
    i1 = inv["1_lightcone"]
    V.append(("I1", "Light-cone identity -xi_i^T g xi_j = |x_i - x_j|^2 / 2", f"< {Cr.LIGHTCONE_TOL:g}",
              f(i1["worst"]), verdict(i1["worst"] < Cr.LIGHTCONE_TOL)))
    i2 = inv["2_woodbury"]
    V.append(("I2", "Woodbury dual inverse (N = 256, K_s = 64)", f"< {Cr.WOODBURY_TOL:g}", f(i2["rel_error"]),
              verdict(i2["rel_error"] < Cr.WOODBURY_TOL)))
    i3 = inv["3_bose_commutation"]
    V.append(("I3", "Bose-Einstein commutation M~^T M~ = P (M^T M) P^T", f"< {Cr.COMMUTE_TOL:g}", f(i3["worst"]),
              verdict(i3["worst"] < Cr.COMMUTE_TOL)))
    i4 = inv["4_field"]
    V.append(("I4", "Analytic field force against central differences", f"< {Cr.FORCE_TOL:g}", f(i4["worst"]),
              verdict(i4["worst"] < Cr.FORCE_TOL)))
    i5 = inv["5_gpu_hash"]
    ok5 = i5["worst"] >= Cr.RECALL_MIN and i5["numpy_calls_in_forward"] == 0 and i5["host_transfers_in_forward"] == 0
    V.append(("I5", "GPU hash k-NN recall at N = 1,024 and 4,096; NumPy calls in forward",
              f"≥ {Cr.RECALL_MIN}; 0 calls", f"{f(i5['worst'])}; {i5['numpy_calls_in_forward']} calls", verdict(ok5)))
    i6 = inv["6_se3_cayley_menger"]
    ok6 = (i6["rel_error"] < Cr.EQUIV_TOL and i6["sigma6_over_sigma1"] < Cr.CM_TOL and i6["triangle_violations"] == 0
           and i6["triples"] >= Cr.TRIPLES_MIN)
    V.append(("I6", "SE(3) equivariance (R^3 stage); Cayley-Menger rank; triangle inequality",
              f"< {Cr.EQUIV_TOL:g}; < {Cr.CM_TOL:g}; 0 of ≥ {Cr.TRIPLES_MIN:,}",
              f"{f(i6['rel_error'])}; {f(i6['sigma6_over_sigma1'])}; {i6['triangle_violations']} of {i6['triples']:,}",
              verdict(ok6)))
    g7 = {k[len("7_gradients_"):]: v for k, v in inv.items() if k.startswith("7_gradients_")}
    ok7 = all(not v["bad"] for v in g7.values())
    V.append(("I7", "Every BMH-Net gradient finite and non-zero", "0 bad tensors",
              ", ".join(f"{k}: {len(v['bad'])} of {v['parameters']}" for k, v in g7.items()), verdict(ok7)))
    # ------------------------------------------------------------------ A
    d_all, d256 = dense["test"]["all"], dense["test"]["256"]
    rm, rs = fm("rmsd")
    am, as_ = fm("agreement")
    cm, cs = fm("contacts")
    om, os_ = fm("overlap")
    lm, ls = fm("latency_ms", "256")
    pm, ps = fm_train("peak_train_mb")
    n_s = len(full)
    V.append(("A1", f"BMH-Full RMSD below Dense ({n_s}-seed mean)", "RMSD_BMH < RMSD_Dense",
              f"{f(rm, 2)} ± {f(rs, 2)} vs {f(d_all['rmsd'], 2)}", verdict(rm < d_all["rmsd"])))
    V.append(("A2", f"BMH-Full distance agreement above Dense ({n_s}-seed mean)", "agr_BMH > agr_Dense",
              f"{f(am)} ± {f(as_)} vs {f(d_all['agreement'])}", verdict(am > d_all["agreement"])))
    V.append(("A3", f"BMH-Full contact recovery ({n_s}-seed mean)", f"> {Cr.CONTACT_MIN}",
              f"{f(cm, 2)} ± {f(cs, 2)}", verdict(cm > Cr.CONTACT_MIN)))
    V.append(("A4", f"BMH-Full overlap rate ({n_s}-seed mean)", f"< {pct(Cr.OVERLAP_MAX, 1)}",
              f"{pct(om)} ± {pct(os_)}", verdict(om < Cr.OVERLAP_MAX)))
    V.append(("A5", "BMH-Full inference latency at N = 256 below Dense", "t_BMH < t_Dense",
              f"{f(lm, 1)} ms vs {f(d256['latency_ms'], 1)} ms", verdict(lm < d256["latency_ms"])))
    V.append(("A6", "BMH-Full peak training memory below Dense", "peak_BMH < peak_Dense",
              f"{f(pm / 1024, 2)} GB vs {f(dense['train']['peak_train_mb'] / 1024, 2)} GB",
              verdict(pm < dense["train"]["peak_train_mb"])))
    # ------------------------------------------------------------------ B
    for i, name in enumerate(ABLATIONS, 1):
        r = ab.get(f"{name}/seed0")
        if r is None or s0 is None:
            V.append((f"B{i}", f"BMH-Full above {name} (seed 0)", "agr_Full > agr_ablation", "not run", verdict(False)))
            continue
        a_f, a_a = s0["test"]["all"]["agreement"], r["test"]["all"]["agreement"]
        dlt = a_f - a_a
        note = f"; Δ {f(dlt)}, |Δ| < {Cr.RESOLUTION}: not resolved" if abs(dlt) < Cr.RESOLUTION else f"; Δ {f(dlt)}"
        V.append((f"B{i}", f"BMH-Full agreement above {name} (seed 0)", "agr_Full > agr_ablation",
                  f"{f(a_f)} vs {f(a_a)}{note}", verdict(dlt > 0)))
    # ------------------------------------------------------------------ C
    fits = sc.get("fits", {})
    rows_c = sc.get("rows", [])
    reached = any(r["N"] == max(r2["N"] for r2 in rows_c) and r["N"] >= 32768 for r in rows_c) if rows_c else False
    ta = fits.get("time_alpha")
    V.append(("C1", f"BMH-Net forward time exponent, N ≥ {Cr.FIT_N_MIN:,} through 32,768", f"α ≤ {Cr.ALPHA_MAX}",
              f"α = {f(ta, 2)}" + ("" if reached else " (N = 32,768 not reached)"),
              verdict(ta is not None and ta <= Cr.ALPHA_MAX and reached)))
    mb = fits.get("mem_beta_fixed_chunk")
    V.append(("C2", "BMH-Net peak memory exponent at a fixed fiber chunk", f"β ≤ {Cr.BETA_MAX}", f"β = {f(mb, 2)}",
              verdict(mb is not None and mb <= Cr.BETA_MAX)))
    ca = fits.get("corr_alpha")
    V.append(("C3", "E_corr preprocessing time exponent (GPU, no O(N^2) path)", f"α ≤ {Cr.ALPHA_MAX}", f"α = {f(ca, 2)}",
              verdict(ca is not None and ca <= Cr.ALPHA_MAX)))
    # ------------------------------------------------------------------ D
    fl = fa1["floors"]
    bd = fa.get("BMH-Full", {}).get("test")
    dd = fa1["Dense"]["test"]
    if bd:
        V.append(("D1", "Falsifier consistency: squared-distance error at or above the rank-5 floor",
                  "err_sq ≥ floor", f"{f(bd['sq'])} vs {f(fl['rigorous_sq_floor'])}", verdict(bd["sq"] >= fl["rigorous_sq_floor"])))
        V.append(("D2", "Falsifier: BMH-Full near the best 3D fit", f"err ≤ {Cr.NEAR_FLOOR_RATIO} × SMACOF",
                  f"{f(bd['dist'])} vs {f(fl['smacof_dist'])} (ratio {f(bd['dist'] / fl['smacof_dist'], 2)})",
                  verdict(bd["dist"] <= Cr.NEAR_FLOOR_RATIO * fl["smacof_dist"])))
        V.append(("D3", "Falsifier: BMH-Full beats Dense after MDS", "err_BMH < err_Dense-MDS",
                  f"{f(bd['dist'])} vs {f(dd['dist'])}", verdict(bd["dist"] < dd["dist"])))
    else:
        for k in ("D1", "D2", "D3"):
            V.append((k, "Falsifier", "", "not run", verdict(False)))
    n_pass = sum(v[4] == "**PASS**" for v in V)

    L = []
    L.append("# BMH-Net: results\n")
    L.append("BMH-Net (Bose-Minkowski holographic resolvent geometry) is an implicit geometric operator with "
             "O(N) memory and O(N log N) time per block. It runs on the GPU only. This file is generated by "
             "`src/benchmarks/make_bmh_report.py` from `results/*.json`. The thresholds are in "
             f"`src/bmh/criteria.py`; they were fixed on {Cr.FIXED_ON}.\n")
    L.append(f"**Result: {n_pass} of {len(V)} gates PASS, {len(V) - n_pass} FAIL.**\n")
    L.append("## 1. Verdicts\n")
    L.append(table(["Gate", "Criterion", "Threshold", "Measured", "Verdict"], V))
    L.append("")

    # ------------------------------------------------------------------ comparison table
    L.append("## 2. Direct comparison on the locked Benchmark A test split\n")
    L.append(f"All three models use the same locked splits ({v1['_meta']['splits']['train']} train, "
             f"{v1['_meta']['splits']['val']} validation, {v1['_meta']['splits']['test']} test structures; "
             f"N in {', '.join(str(n) for n in v1['_meta']['sizes'])}), the same {f(v1['_meta']['budget_s'], 0)} s "
             "training budget and a matched parameter count. Dense and GMT-Net v1 values come from "
             "`results/bench_ab.json` (one seed each, not re-run). BMH-Full is the mean ± sample standard deviation "
             f"over seeds {', '.join(str(s) for s in seeds_done)}; the seed-0 column is the direct match.\n")

    def row(label, key, sub="all", scale=1.0, nd=3, src="test"):
        dv = dense[src][sub][key] if src == "test" else dense[src][key]
        gv = gmt[src][sub][key] if src == "test" else gmt[src][key]
        vals = [r[src][sub][key] if src == "test" else r[src][key] for r in full]
        m, s = mean_sd(vals)
        s0v = s0[src][sub][key] if src == "test" else s0[src][key]
        return [label, f(dv * scale, nd), f(gv * scale, nd), f"{f(m * scale, nd)} ± {f(s * scale, nd)}", f(s0v * scale, nd)]
    C = [["Parameters", f(dense["params"]), f(gmt["params"]), f(full[0]["params"]), f(s0["params"])],
         row("Kabsch RMSD (Å)", "rmsd", nd=2),
         ["Best-of-K RMSD (Å)", "n/a (one output)", f(gmt["test"]["all"].get("oracle_rmsd"), 2),
          "{} ± {}".format(*(f(x, 2) for x in fm("oracle_rmsd"))), f(s0["test"]["all"]["oracle_rmsd"], 2)],
         row("Distance agreement", "agreement"),
         row("Contact recovery", "contacts", nd=2),
         row("Overlap rate (%)", "overlap", scale=100, nd=3),
         row("Inference latency, N = 256 (ms)", "latency_ms", sub="256", nd=1),
         row("Time per epoch (s)", "epoch_seconds", src="train", nd=1),
         row("Peak training memory (MB)", "peak_train_mb", src="train", nd=0),
         ["Peak inference memory, N = 256 (MB)", f(dense["peak_infer_mb_N256"], 0), f(gmt["peak_infer_mb_N256"], 0),
          "{} ± {}".format(*(f(x, 0) for x in mean_sd([r["peak_infer_mb_N256"] for r in full]))),
          f(s0["peak_infer_mb_N256"], 0)],
         row("Epochs in the budget", "epochs", src="train", nd=1)]
    L.append(table(["Metric", "Dense", "GMT-Full v1", f"BMH-Full ({n_s} seeds)", "BMH-Full seed 0"], C))
    L.append("")
    L.append("Per seed:\n")
    L.append(table(["Seed", "RMSD", "Best-of-K RMSD", "Agreement", "Contacts", "Overlap", "Best step", "Steps"],
                   [[r["seed"], f(r["test"]["all"]["rmsd"], 2), f(r["test"]["all"]["oracle_rmsd"], 2),
                     f(r["test"]["all"]["agreement"]), f(r["test"]["all"]["contacts"], 2),
                     pct(r["test"]["all"]["overlap"], 3), f(r["train"]["best_step"]), f(r["train"]["steps"])]
                    for r in full]))
    L.append("")
    L.append("By size (BMH-Full mean over seeds; Dense and GMT-Full v1 for reference):\n")
    rows_n = []
    for n in v1["_meta"]["sizes"]:
        k = str(n)
        rows_n.append([k, f(dense["test"][k]["rmsd"], 2), f(gmt["test"][k]["rmsd"], 2), f(fm("rmsd", k)[0], 2),
                       f(dense["test"][k]["agreement"]), f(gmt["test"][k]["agreement"]), f(fm("agreement", k)[0]),
                       f(dense["test"][k]["contacts"], 2), f(gmt["test"][k]["contacts"], 2), f(fm("contacts", k)[0], 2)])
    L.append(table(["N", "RMSD Dense", "RMSD v1", "RMSD BMH", "Agr. Dense", "Agr. v1", "Agr. BMH", "Cont. Dense",
                    "Cont. v1", "Cont. BMH"], rows_n))
    L.append("")

    # ------------------------------------------------------------------ method
    L.append("## 3. Method\n")
    L.append("""Pillar 1 (light cone). Each coordinate x in R^D is lifted to xi(x) = ((1 + |x|^2)/2, (1 - |x|^2)/2, x) on the
null cone of R^{{D+1,1}}, g = diag(-1, +1, ..., +1). Then -xi(x)^T g xi(y) = |x - y|^2 / 2 for all pairs. Each block
computes S = Xi^T V / N ((D+2) x F) and returns -Xi g S, the mean of |x_i - x_j|^2 / 2 v_j, in O(N D F). A vector
update sum_h a_ih (x_i - c_h) with softmax-weighted centroids c_h moves points globally (the gradient of the
light-cone potential). Block 0 starts from spectral coordinates of the Gram hypothesis
G_k = a_k^2 K_nm W K_nm^T + Z diag(c_k^2) Z^T: hop geodesics from {N_LANDMARKS} anchors (GPU cumulative-minimum relaxation),
the Nystrom weight W = (K+^2 + eps^2 I)^{{-1}} K+ of the positive part K+ of the landmark Gram, and learned
projections Z of the filtered ensemble and of its precision features. Subspace iteration in R^N, Gram-Schmidt and a
Cholesky factor of the D_0 x D_0 Rayleigh quotient give coordinates with the distances of the rank-D_0 truncation.

Pillar 2 (Bose-Einstein filter, Woodbury precision). P_beta = (1/{BOSE_TERMS}) sum_{{k=1..{BOSE_TERMS}}} exp(-k beta L), beta in
{{{betas}}}, L the normalised Laplacian of chain + chords, applied to M by a Chebyshev-Bessel series (sparse
products only). With F (K_s x N, K_s = S c_m = {KS}) the filtered ensemble and lambda = {LAMBDA_REL} tr(F F^T)/K_s, the dual
Gram (F F^T + lambda I)^{{-1}} (K_s x K_s) is inverted on the GPU (Newton-Schulz), never the N x N matrix. The
features q_i = p_i / sqrt(1 - |p_i|^2), p = Omega^{{1/2}} F, give the partial correlation <q_i, q_j>. E_corr: the top
{K_CORR} partners per vertex from {N_PROJ} sorted random projections (window {W_PROJ}), with |i - j| <= {WINDOW} and chord neighbourhoods
masked. Every block applies F_prec^T (W_mix (F_prec V)).

Pillar 3 (field, proximity). G(r) = (r^2 + 1)^{{-1/2}} ~ sum_{{m=1..{M_T}}} w_m exp(-t_m r^2); each Gaussian is factored
by {N_FEAT} orthogonal random Fourier features in the native fiber dimension. Field and exact gradient cost
O(N M_t R (D + H)). Proximity edges: {N_PROBES} rotated and shifted Z-order hashes (mx.argsort), {W_SCAN} candidates per hash, one
round of neighbour-of-neighbour descent, exact top {K_NN}. In R^3 the hash and the field use the closed-form principal
frame of the fiber, so the R^3 stage is SE(3)-equivariant.

Pillar 4 (strip, funnel). Strip edges: chain, window (2..{WINDOW}), dilated ({dil}), chords, E_corr, k-NN.
Coordinate steps use an adaptive per-edge scale {S0} exp(clip(b(m), -2, 2)). Dimension drops {drops}
project with W_l on the Stiefel manifold (product of Householder reflections, W^T W = I); blocks 2-5 add the cooling
penalty |X - X W W^T|^2 / |X|^2 for the composite map to R^3. Blocks 6-7 apply SE(3) frame updates.
""".format(**design()))

    # ------------------------------------------------------------------ invariants detail
    L.append("## 4. Invariant tests (before training)\n")
    L.append(f"`tests/test_bmh_invariants.py`. Test log: `{tests.read_text().strip() if tests.exists() else 'n/a'}` "
             "(the GMT-Net v1 tests and the BMH tests in one run).\n")
    sn = inv["3b_contact_snr"]["mean"]
    rows_i = [["1 light cone", f"float32 GPU on centred unit-r_g coordinates: D = 3: {f(i1['by_dim']['3']['rel_error_gpu_f32'])}, "
               f"D = 16: {f(i1['by_dim']['16']['rel_error_gpu_f32'])}; float64: {f(i1['by_dim']['16']['rel_error_f64'])}; "
               f"|xi^T g xi| ≤ {f(max(v['null_norm_max'] for v in i1['by_dim'].values()))}"],
              ["1b Nystrom (supporting)", f"Euclidean landmarks, relative distance error {f(inv['1b_nystrom_supporting']['rel_dist_error'])}"],
              ["2 Woodbury", f"synthetic {f(i2['rel_error'])}; validation structure, K_s = 256, three temperatures: "
               + ", ".join(f(x) for x in i2["validation_N256_Ks256_rel_error"])],
              ["3 commutation", f"per beta: {', '.join(f(x) for x in i3['rel_error'])}; Chebyshev degree "
               f"{i3['chebyshev_degree']}, error against expm: {', '.join(f(x) for x in i3['chebyshev_vs_expm_rel_error'])}"],
              ["4 field force", f"D = 3: {f(i4['force_vs_central_difference']['3'])}, D = 16: {f(i4['force_vs_central_difference']['16'])}"],
              ["5 hash", "; ".join(f"N = {k}: recall {f(v['bmh_gpu_hash'])} (hash only {f(v['bmh_hash_only_no_refine'])}, "
                                    f"R^16 {f(v['bmh_gpu_hash_R16'])}, v1 Morton {f(v['gmt_v1_morton'])})"
                                    for k, v in i5["recall"].items())
               + f"; NumPy calls {i5['numpy_calls_in_forward']}, host transfers {i5['host_transfers_in_forward']}, "
                 f"CPU-stream uses in source {i5['cpu_stream_uses_in_source']}"],
              ["6 SE(3), Cayley-Menger", f"equivariance {f(i6['rel_error'])} (blocks moved the input by "
               f"{f(i6['relative_displacement_by_blocks'])}); sigma_6/sigma_1 {f(i6['sigma6_over_sigma1'])}; "
               f"{i6['triangle_violations']} violations of {i6['triples']:,} triples"],
              ["7 gradients", "; ".join(f"{k}: {v['parameters']} tensors, loss {f(v['loss'])}" for k, v in g7.items())]]
    L.append(table(["Test", "Measured"], rows_i))
    L.append("")
    L.append("Field accuracy. The 5-term Gaussian fit has a maximum relative error of "
             f"{f(i4['fit_max_rel_error'])} on r in [0, {design()['R_FIT']}]; the specification asks for {f(Cr.QUAD_FIT_TOL)}: "
             f"{'met' if i4['fit_meets_spec'] else 'not met'}. Relative L2 error of the random-feature field:\n")
    L.append(table(["N", "phi vs exact kernel", "grad vs exact kernel", "phi vs Gaussian sum", "Gaussian sum vs exact"],
                   [[k, f(v["rel_l2_phi_vs_exact_kernel"]), f(v["rel_l2_grad_vs_exact_kernel"]),
                     f(v["rel_l2_phi_vs_gaussian_sum"]), f(v["rel_l2_gaussian_sum_vs_exact"])]
                    for k, v in i4["kernel_error"].items()]))
    L.append("")
    L.append(f"Contact signal on the locked validation set ({inv['3b_contact_snr']['structures']} structures):\n")
    L.append(table(["Score", "Vertex-pair SNR", "Segment-pair SNR"],
                   [["raw correlation (v1 score)", f(sn["snr_raw"], 2), f(sn["seg_snr_raw"], 2)],
                    ["Bose-Einstein filtered", f(sn["snr_bose"], 2), f(sn["seg_snr_bose"], 2)],
                    ["filtered + Woodbury partial correlation", f(sn["snr_bose_woodbury"], 2), f(sn["seg_snr_bose_woodbury"], 2)]]))
    L.append("")
    L.append(table(["Extractor", "Edge precision", "Contact-pair recall"],
                   [["GMT-Net v1 topk_exact, k = 4", f(sn["prec_v1_k4"]), f(sn["rec_v1_k4"])],
                    ["GMT-Net v1 topk_exact, k = 6", f(sn["prec_v1_k6"]), f(sn["rec_v1_k6"])],
                    ["BMH E_corr (filter + Woodbury + GPU hash), k = 6", f(sn["prec_bmh"]), f(sn["rec_bmh"])]]))
    L.append("")
    L.append(f"The filter and the Woodbury step lower both SNR measures (segment-pair gain "
             f"{f(sn['seg_snr_gain_bose_woodbury'], 2)}x, not an increase). The BMH extractor finds at least one edge in "
             f"more realised contact pairs ({f(sn['rec_bmh'])} against {f(sn['rec_v1_k6'])} for v1 at the same k). "
             f"Its edge precision is {'lower' if sn['prec_bmh'] < sn['prec_v1_k6'] else 'not lower'} "
             f"({f(sn['prec_bmh'])} against {f(sn['prec_v1_k6'])}). " + sentence(inv["3b_contact_snr"]["note"]) + "\n")

    # ------------------------------------------------------------------ B
    L.append("## 5. Benchmark B: ablations (seed 0, 600 s each)\n")
    rb = [["BMH-Full", f(s0["params"]), f(s0["test"]["all"]["rmsd"], 2), f(s0["test"]["all"]["agreement"]),
           f(s0["test"]["all"]["contacts"], 2), pct(s0["test"]["all"]["overlap"], 3), "-"]]
    for name in ABLATIONS:
        r = ab.get(f"{name}/seed0")
        if r:
            t = r["test"]["all"]
            rb.append([name, f(r["params"]), f(t["rmsd"], 2), f(t["agreement"]), f(t["contacts"], 2),
                       pct(t["overlap"], 3), f(s0["test"]["all"]["agreement"] - t["agreement"])])
    L.append(table(["Model", "Parameters", "RMSD", "Agreement", "Contacts", "Overlap", "Δ agreement (Full - model)"], rb))
    L.append("")
    sp = [abs(full[i]["test"]["all"]["agreement"] - full[j]["test"]["all"]["agreement"])
          for i in range(len(full)) for j in range(i + 1, len(full))]
    if sp:
        L.append(f"Seed-to-seed spread of BMH-Full agreement (largest pairwise difference): {f(max(sp))}. An ablation "
                 "difference smaller than this spread is not evidence for the component.\n")

    # ------------------------------------------------------------------ C
    L.append("## 6. Benchmark C: scaling (Apple M4 Pro, 24 GB)\n")
    g1 = {r["N"]: r for r in sc1.get("gmt", [])}
    d1 = {r["N"]: r for r in sc1.get("dense", [])}
    rc = []
    for r in rows_c:
        n = r["N"]
        dn = d1.get(n, {})
        rc.append([f(n), f(r["default"]["ms"], 1), r["default"]["fiber_chunk"], f(r["default"]["peak_mb"], 0),
                   f(r["fixed"]["ms"], 1), f(r["fixed"]["peak_mb"], 0), f(r["corr_ms"], 1), f(r["prep_ms"], 1),
                   f(g1[n]["ms"], 1) if n in g1 else "n/a", f(g1[n]["peak_mb"], 0) if n in g1 else "n/a",
                   f(g1[n]["corr_ms"], 1) if n in g1 else "n/a",
                   ("skipped (est. " + f(dn["est_gb"], 1) + " GB)") if dn.get("skipped") else (f(dn.get("ms"), 1) if dn else "n/a")])
    L.append(table(["N", "BMH ms", "chunk", "BMH peak MB", "BMH ms (chunk 1)", "BMH peak MB (chunk 1)", "BMH E_corr ms",
                    "BMH prep ms", "v1 ms", "v1 peak MB", "v1 E_corr ms (CPU)", "Dense ms"], rc))
    L.append("")
    f1 = sc1.get("fits", {})
    L.append(table(["Fit (N ≥ " + f"{Cr.FIT_N_MIN:,})", "BMH-Net", "GMT-Net v1"],
                   [["forward time α (default chunk)", f(fits.get("time_alpha"), 2), f(f1.get("gmt_time_alpha_N_ge_2048"), 2)],
                    ["forward time α (chunk 1)", f(fits.get("time_alpha_fixed_chunk"), 2), "n/a"],
                    ["peak memory β (chunk 1)", f(fits.get("mem_beta_fixed_chunk"), 2), "n/a"],
                    ["peak memory β (default chunk)", f(fits.get("mem_beta_default"), 2), f(f1.get("gmt_mem_beta_N_ge_2048"), 2)],
                    ["E_corr time α", f(fits.get("corr_alpha"), 2), "n/a"],
                    ["full preprocessing time α", f(fits.get("prep_alpha"), 2), "n/a"],
                    ["Dense time α (N ≥ 512)", "n/a", f(f1.get("dense_time_alpha_N_ge_512"), 2)]]))
    L.append("")
    gp = sc.get("_meta", {}).get("guard_peaks") or {}
    if rows_c:
        L.append(f"Weights: `{sc['_meta']['weights']}`. Geodesic relaxation rounds at the largest N: "
                 f"{rows_c[-1]['geo_rounds']}. Memory guard peaks: MLX {f(gp.get('mlx_peak_gb'), 2)} GB, process RSS "
                 f"{f(gp.get('rss_peak_gb'), 2)} GB (limit {LIMIT_GB} GB).\n")

    # ------------------------------------------------------------------ D
    L.append("## 7. Benchmark D: 10D rank-12 falsifier\n")
    if bd:
        rd = [["rank-5 Eckart-Young floor (squared distances)", "-", f(fl["rigorous_sq_floor"])],
              ["SMACOF best 3D fit", f(fl["smacof_dist"]), f(fl["smacof_sq"])],
              ["Dense raw N x N output", f(dd["raw_dist"]), f(dd["raw_sq"])],
              ["Dense after MDS to R^3", f(dd["dist"]), f(dd["sq"])],
              ["GMT-Full v1", f(fa1["GMT-Full"]["test"]["dist"]), f(fa1["GMT-Full"]["test"]["sq"])],
              ["BMH-Full", f(bd["dist"]), f(bd["sq"])]]
        L.append(table(["Output", "relative distance error", "relative squared-distance error"], rd))
        L.append("")
        bl = fa["BMH-Full"]["blocks"]
        L.append("BMH-Full distance error of the selected fiber after each block (native dimension):\n")
        L.append(table(["Block"] + bl["labels"], [["dim"] + [str(d) if d else "-" for d in bl["dims"]],
                                                  ["error"] + [f(x) for x in bl["rel_dist"]]]))
        L.append("")

    # ------------------------------------------------------------------ development log
    L.append("## 8. Development log (before the locked runs)\n")
    L.append(dev.get("_note", "") + "\n")
    L.append(table(["#", "Component", "Observation", "Value", "Change"],
                   [[e["id"], e["component"], e["observed"], value_text(e.get("value", "-")), e["change"]]
                    for e in dev.get("entries", [])]))
    L.append("")
    if lock.exists():
        L.append(f"Code lock: `results/bmh_code_lock/sha256_before_runs.txt` ({lock.read_text().strip().splitlines()[-1]}).\n")

    # ------------------------------------------------------------------ deviations and limitations
    L.append("## 9. Deviations from the specification\n")
    dv = [f"Gaussian fit: {design()['M_T']} terms reach a maximum relative error of {f(i4['fit_max_rel_error'])}, not "
          f"{f(Cr.QUAD_FIT_TOL)}. The best fit of the restarted least-squares search (r in [0, {design()['R_FIT']}], three decades of "
          f"(r^2 + 1)^(-1/2)) does not reach that tolerance; the number of terms was kept at {design()['M_T']}.",
          f"Chebyshev degree: the heat kernels need degree {i3['chebyshev_degree']} for a coefficient tail below {__import__('bmh.resolvent', fromlist=['x']).CHEB_TOL:g} "
          f"at k beta = {design()['kbeta']:g}, not 4 steps. Each step is one sparse O(N) product.",
          "Contact SNR: the Bose-Einstein filter and the Woodbury precision lower the vertex-pair and segment-pair SNR "
          "(section 4). The claimed increase is not reproduced. Contact-pair recall of E_corr increases.",
          "Woodbury features use F_prec = Omega^{1/2} F with the partial-correlation normalisation "
          "q_i = p_i / sqrt(1 - |p_i|^2).",
          f"Proximity search: P = {design()['N_PROBES']} hashes with w = {design()['W_SCAN']} give recall "
          + ", ".join(f(v["bmh_hash_only_no_refine"]) for v in i5["recall"].values())
          + "; one neighbour-of-neighbour round brings it to "
          + ", ".join(f(v["bmh_gpu_hash"]) for v in i5["recall"].values()) + ".",
          "Field force: the gradient does not pass through the force direction grad(phi)/rms (development log "
          "entry 6); the amplitudes and the charges are trained.",
          "Equivariance: exact in the R^3 stage (principal frame); in R^D, D > 3, the random features fix an "
          "orientation, so blocks 0-5 are rotation-equivariant in distribution only.",
          "Geodesic preprocessing reads one scalar per relaxation round to the host (convergence test). This happens "
          "in preprocessing, not in the forward pass.",
          "Matrix functions use Newton-Schulz iterations because MLX runs its factorisations on the CPU stream.",
          "Benchmark harness corrections after the code lock (no change to `src/bmh/`, to the gates or to the trained "
          "weights): (a) `Module.load_weights` read the numeric funnel keys as list indices and stopped the first "
          "scaling run with a KeyError; `bmh_bench.load_checkpoint` sets each saved tensor at its exact path and checks "
          "its shape. (b) The scaling rows stored seconds under the key `ms`; they are now stored in "
          "milliseconds. Exponents do not depend on the unit. Benchmark C was run again after each correction. The "
          "figure script layout was also changed after the first plots (labels, log axis on the falsifier panel)."]
    L += [f"{i}. {t}" for i, t in enumerate(dv, 1)]
    L.append("")
    L.append("## 10. Limitations\n")
    lim = [f"Dense and GMT-Net v1 have one seed each; BMH-Full has {n_s}. Ablations have one seed each.",
           "The BMH design went through the development changes of section 8 on the train and validation splits. Dense "
           "received no change after its v1 run. This asymmetry favours BMH-Net.",
           "The random-feature field approximates the softened Coulomb kernel with the relative errors of section 4; it "
           "is a learned feature, not an accurate physical field.",
           "Benchmark C uses synthetic inputs of the Benchmark A generator with seed-0 weights; Dense and GMT-Net v1 rows "
           "come from the v1 run on the same machine (`results/gmt_scaling.json`), not from a new run.",
           "Timing exponents vary between runs of the same code by a few hundredths (v1 observation)."]
    L += [f"{i}. {t}" for i, t in enumerate(lim, 1)]
    L.append("")
    L.append("## 11. Reproduction\n")
    L.append("```bash\n./reproduce_bmh.sh\n```\n\nOr step by step:\n\n```bash\ncd src\n"
             "PYTHONPATH=. python -m pytest ../tests -q\n"
             "PYTHONPATH=. python -m benchmarks.bmh_bench ab-all --budget 600\n"
             "PYTHONPATH=. python -m benchmarks.bmh_bench scaling\n"
             "PYTHONPATH=. python -m benchmarks.bmh_bench falsifier --budget 300\n"
             "PYTHONPATH=. python -m benchmarks.make_bmh_figures\n"
             "PYTHONPATH=. python -m benchmarks.make_bmh_report\n```\n")
    L.append("(c) 2026 Vlad-Andrei Pomirleanu.\n")
    (ROOT / "RESULTS_BMH.md").write_text("\n".join(L))
    print(f"RESULTS_BMH.md written: {n_pass}/{len(V)} PASS")


if __name__ == "__main__":
    main()
