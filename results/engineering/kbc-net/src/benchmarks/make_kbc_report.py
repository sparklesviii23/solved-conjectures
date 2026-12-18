"""Generates RESULTS_KBC.md from results/*.json, src/kbc/criteria.py and the module constants.

Run:  python -m benchmarks.make_kbc_report

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from bmh import criteria as CrB
from gmt.guard import LIMIT_GB
from kbc import criteria as Cr
from kbc import krein as Kr
from kbc import model as Md
from kbc import train as Tr
from benchmarks import data as D

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
LOCK = RES / "kbc_code_lock"


def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else {}


def f(x, n=3):
    if x is None:
        return "n/a"
    return f"{x:.2e}" if x != 0 and abs(x) < 1e-3 else f"{x:.{n}f}"


def pm(v, n):
    return f"{np.mean(v):.{n}f} ± {np.std(v, ddof=1):.{n}f}" if len(v) > 1 else f"{np.mean(v):.{n}f}"


def table(head, rows):
    esc = lambda c: str(c).replace("|", "\\|")                                      # noqa: E731
    return "\n".join(["| " + " | ".join(map(esc, r)) + " |" for r in [head, ["---"] * len(head)] + rows])


class Data:
    def __init__(self):
        self.inv, self.ab, self.sc, self.fa = (load(f"kbc_{k}.json") for k in ("invariants", "ab", "scaling", "falsifier"))
        refs = load("kbc_references.json")
        self.v1, self.bmh = refs["bench_ab"], refs["bmh_ab"]
        self.s1, self.sb = refs["scaling"], refs["bmh_scaling"]
        self.f1, self.fb = refs["falsifier"], refs["bmh_falsifier"]["BMH-Full"]
        self.ibmh = refs["bmh_invariants"]
        self.n = max(self.v1["_meta"]["sizes"])
        self.dev = load("kbc_dev_log.json")
        self.full = [self.ab[f"KBC-Full/seed{s}"] for s in Cr.SEEDS if f"KBC-Full/seed{s}" in self.ab]
        self.bfull = [self.bmh[f"BMH-Full/seed{s}"] for s in CrB.SEEDS]
        self.dense, self.gmt = self.v1["Dense"], self.v1["GMT-Full"]


def get(r, k, N="all"):
    return r["test"][str(N)][k]


def verdicts(d: Data):
    i, G = d.inv, []
    add = lambda g, c, t, m, ok: G.append((g, c, t, m, bool(ok)))                    # noqa: E731
    e = i["1_full_rank"]
    add("I1", f"Cross factorisation and triangle products against dense products, p = N = {e['N']}", f"< {Cr.EXACT_TOL:g}",
        f(e["worst"]), e["worst"] < Cr.EXACT_TOL)
    e = i["2_residual"]
    add("I2", "Exact residual on every active edge", f"< {Cr.RESIDUAL_TOL:g}", f(e["max_abs_error"]),
        e["max_abs_error"] < Cr.RESIDUAL_TOL)
    e = i["3_sample_modes"]
    add("I3", f"Segment-pair SNR kept by r_s = {e['r_s']} sample modes; time at N = {e['N']:,}",
        f"> {Cr.SNR_KEEP_MIN:.0%}; < {Cr.SVD_MS_MAX:g} ms", f"{e['kept']:.0%}; {e['ms_at_N_max']:.2f} ms",
        e["kept"] > Cr.SNR_KEEP_MIN and e["ms_at_N_max"] < Cr.SVD_MS_MAX)
    e = i["4_krein"]
    add("I4", "Krein operator against D^2; spectral start, Kabsch RMSD", f"< {Cr.KREIN_TOL:g}; < {Cr.SPECTRAL_RMSD_MAX:g}",
        f"{f(e['operator_rel_error'])}; {f(e['worst_rmsd'])}",
        e["operator_rel_error"] < Cr.KREIN_TOL and e["worst_rmsd"] < Cr.SPECTRAL_RMSD_MAX)
    e = i["5_geometry"]
    add("I5", "Stress decrease; SE(3) equivariance; Cayley-Menger rank; triangle inequality",
        f"strict; < {Cr.EQUIV_TOL:g}; < {Cr.CM_TOL:g}; 0 of ≥ {Cr.TRIPLES_MIN:,}",
        f"{'strict' if e['strictly_decreasing'] else 'not strict'}; {f(e['equivariance'])}; {f(e['sigma6_over_sigma1'])}; "
        f"{e['triangle_violations']} of {e['triples']:,}",
        e["strictly_decreasing"] and e["equivariance"] < Cr.EQUIV_TOL and e["sigma6_over_sigma1"] < Cr.CM_TOL
        and e["triangle_violations"] == 0 and e["triples"] >= Cr.TRIPLES_MIN)
    e = i["6_gpu"]
    n = sum(c["numpy"] + c["host"] for c in e["counts"].values())
    add("I6", "NumPy calls and host transfers in forward; CPU-stream uses in source", "0; 0",
        f"{n}; {e['cpu_stream_uses_in_source']}", n == 0 and e["cpu_stream_uses_in_source"] == 0)
    g = {k.split("/")[1]: v for k, v in i.items() if k.startswith("7_gradients/")}
    bad = sum(v["bad"] for v in g.values())
    add("I7", f"Finite, non-zero gradients, {len(g)} variants", "0 bad tensors",
        f"{bad} of {sum(v['tensors'] for v in g.values())}", bad == 0 and len(g) == len(Md.VARIANTS))

    v = {k: [get(r, k) for r in d.full] for k in ("rmsd", "agreement", "contacts", "overlap")}
    q = {k: get(d.dense, k) for k in v}
    lat = [get(r, "latency_ms", d.n) for r in d.full]
    mem = [r["train"]["peak_train_mb"] / 1024 for r in d.full]
    s = f"{len(d.full)}-seed mean"
    add("A1", f"RMSD below Dense ({s})", f"< {q['rmsd']:.5f}", pm(v["rmsd"], 5), np.mean(v["rmsd"]) < q["rmsd"])
    add("A2", f"Distance agreement above Dense ({s})", f"> {q['agreement']:.3f}", pm(v["agreement"], 3),
        np.mean(v["agreement"]) > q["agreement"])
    add("A3", f"Near-pair recovery ({s})", f"> {Cr.CONTACT_MIN}", pm(v["contacts"], 2), np.mean(v["contacts"]) > Cr.CONTACT_MIN)
    add("A4", f"Overlap rate ({s})", f"< {Cr.OVERLAP_MAX:.1%}", pm([100 * x for x in v["overlap"]], 6) + "%",
        np.mean(v["overlap"]) < Cr.OVERLAP_MAX)
    ld, md = get(d.dense, "latency_ms", d.n), d.dense["train"]["peak_train_mb"] / 1024
    add("A5", f"Inference latency at N = {d.n} below Dense", f"< {ld:.1f} ms", f"{pm(lat, 1)} ms", np.mean(lat) < ld)
    add("A6", "Peak training memory below Dense", f"< {md:.2f} GiB", f"{pm(mem, 2)} GiB", np.mean(mem) < md)
    a0 = get(d.ab["KBC-Full/seed0"], "agreement")
    for k, name in enumerate(Cr.ABLATIONS, 1):
        x = get(d.ab[f"{name}/seed0"], "agreement")
        note = "" if abs(a0 - x) >= Cr.RESOLUTION else f" (|Δ| < {Cr.RESOLUTION})"
        add(f"B{k}", f"KBC-Full agreement above {name} (seed 0)", "Δ > 0", f"{a0:.6f} vs {x:.6f}; Δ {a0 - x:+.6f}{note}", a0 > x)
    ft, last = d.sc["fits"], d.sc["rows"][-1]
    done = last["N"] == Cr.N_MAX
    pk = d.sc["_meta"]["guard_peaks"]["mlx_peak_gb"]
    add("C1", f"Forward time exponent, N ≥ {Cr.FIT_N_MIN:,} through {last['N']:,}", f"α ≤ {Cr.ALPHA_MAX}", f"α = {ft['time_alpha']:.2f}",
        done and ft["time_alpha"] <= Cr.ALPHA_MAX)
    add("C2", f"Peak memory exponent; N = {Cr.N_MAX:,} inside the limit", f"β ≤ {Cr.BETA_MAX}; < {Cr.MEM_LIMIT_GB} GiB",
        f"β = {ft['mem_beta']:.2f}; {last['chunked']['peak_mb'] / 1024:.2f} GiB",
        done and ft["mem_beta"] <= Cr.BETA_MAX and pk < Cr.MEM_LIMIT_GB)
    add("C3", "Preprocessing time exponent", f"α ≤ {Cr.ALPHA_MAX}", f"α = {ft['prep_alpha']:.2f}",
        done and ft["prep_alpha"] <= Cr.ALPHA_MAX)
    t, fl = d.fa["KBC-Full"]["test"], d.f1["floors"]
    dm = d.f1["Dense"]["test"]["dist"]
    add("D1", "Falsifier: squared-distance error at or above the output rank bound", f"≥ {fl['rigorous_sq_floor']:.3f}", f(t["sq"]),
        t["sq"] >= fl["rigorous_sq_floor"])
    lim = Cr.NEAR_FLOOR_RATIO * fl["smacof_dist"]
    add("D2", f"Falsifier: distance error ≤ {Cr.NEAR_FLOOR_RATIO} × SMACOF", f"≤ {lim:.4f}",
        f"{t['dist']:.4f} (ratio {t['dist'] / fl['smacof_dist']:.2f})", t["dist"] <= lim)
    add("D3", "Falsifier: distance error below Dense after MDS", f"< {dm:.3f}", f(t["dist"]), t["dist"] < dm)
    return G


def comparison(d: Data):
    one = [d.dense, d.gmt]
    many = [d.bfull, d.full]
    rows = [["Training seeds"] + ["1", "1"] + [str(len(m)) for m in many],
            ["Parameters"] + [f"{r['params']:,}" for r in one] + [f"{m[0]['params']:,}" for m in many]]
    for key, lab, n, sc in (("rmsd", "Kabsch RMSD", 5, 1), ("agreement", "Distance agreement", 3, 1),
                            ("contacts", "Near-pair recovery", 2, 1), ("overlap", "Overlap rate (%)", 6, 100)):
        rows.append([lab] + [f"{sc * get(r, key):.{n}f}" for r in one] + [pm([sc * get(r, key) for r in m], n) for m in many])
    rows.append([f"Inference latency, N = {d.n} (ms)"] + [f"{get(r, 'latency_ms', d.n):.1f}" for r in one]
                + [pm([get(r, "latency_ms", d.n) for r in m], 1) for m in many])
    for lab, fn, n in (("Peak training memory (MiB)", lambda r: r["train"]["peak_train_mb"], 0),
                       (f"Peak inference memory, N = {d.n} (MiB)", lambda r: r[f"peak_infer_mb_N{d.n}"], 0),
                       ("Epochs in the budget", lambda r: r["train"]["epochs"], 1)):
        rows.append([lab] + [f"{fn(r):.{n}f}" for r in one] + [pm([fn(r) for r in m], n) for m in many])
    a = lambda fits, k: f"{fits[k]:.2f}"                                              # noqa: E731
    f1, fb, fk = d.s1["fits"], d.sb["fits"], d.sc["fits"]
    rows.append(["Forward time exponent"] + [a(f1, "dense_time_alpha_N_ge_512"), a(f1, "gmt_time_alpha_N_ge_2048"),
                                             a(fb, "time_alpha"), a(fk, "time_alpha")])
    rows.append(["Preprocessing time exponent", "n/a", "n/a", a(fb, "prep_alpha"), a(fk, "prep_alpha")])
    rows.append(["Falsifier distance error"] + [f(d.f1["Dense"]["test"]["dist"]) + " (after MDS)", f(d.f1["GMT-Full"]["test"]["dist"]),
                                                f(d.fb["test"]["dist"]), f(d.fa["KBC-Full"]["test"]["dist"])])
    return table(["Metric", "Dense", "GMT-Full v1", "BMH-Full", "KBC-Full"], rows)


def main():
    d = Data()
    gates = verdicts(d)
    passed = sum(row[-1] for row in gates)
    meta, dev = d.v1["_meta"], d.dev
    fk, fl = d.fa["KBC-Full"], d.f1["floors"]
    fits = d.sc["fits"]
    base = get(d.full[0], "agreement")
    spread = np.ptp([get(r, "agreement") for r in d.full])
    lines = [
        "# KBC-Net numerical results", "Vlad-Andrei Pomirleanu",
        f"**{passed} PASS · {len(gates) - passed} FAIL · {len(gates)} criteria**",
        "## Acceptance criteria",
        f"The criteria in `src/kbc/criteria.py` apply to the values before rounding. The reference date is {Cr.FIXED_ON}.",
        table(["ID", "Criterion", "Limit", "Result", "Verdict"],
              [[*row[:4], "**PASS**" if row[4] else "**FAIL**"] for row in gates]),
        "## Benchmark A", "The comparison uses the same test set for each method. The reference files supply the Dense, GMT-Full v1 and BMH-Full results.",
        f"The test set contains {get(d.full[0], 'count')} point sets. The time limit for each run is {meta['budget_s']:g} s.",
        "The symbol ± gives the sample standard deviation across seeds. RMSD uses the input coordinate unit.",
        comparison(d),
        table(["Seed", "RMSD", "Agreement", "Near-pair recovery", "Overlap (%)", "Best step", "Steps"],
              [[r["seed"], f(get(r,"rmsd"), 4), f(get(r,"agreement"), 6), f(get(r,"contacts"), 5),
                f(100*get(r,"overlap"), 5), r["train"]["best_step"], r["train"]["steps"]] for r in d.full]),
        table(["N", "Dense agreement", "GMT-Full v1 agreement", "BMH-Full agreement", "KBC-Full agreement"],
              [[n] + [f(np.mean([get(r,"agreement",n) for r in group]), 5)
                      for group in ([d.dense], [d.gmt], d.bfull, d.full)] for n in meta["sizes"]]),
        "## Benchmark B",
        f"Each component test uses seed {d.full[0]['seed']}. The range of KBC-Full agreement across seeds is {spread:.6f}.",
        "A positive difference satisfies the criterion. A single seed cannot establish the effect across seeds.",
        f"All absolute differences are below the resolution of {Cr.RESOLUTION}." if all(abs(base-get(r,"agreement")) < Cr.RESOLUTION for r in d.ab.values() if r["seed"] == d.full[0]["seed"]) else "",
        table(["Method", "Parameters", "RMSD", "Agreement", "Full minus variant", "Steps"],
              [[r["name"], r["params"], f(get(r,"rmsd"),4), f(get(r,"agreement"),6),
                f"{base-get(r,'agreement'):+.6f}", r["train"]["steps"]]
               for r in d.ab.values() if r["seed"] == d.full[0]["seed"]]),
        "## Benchmark C",
        f"The Apple M4 Pro uses a fixed chunk size for the fits. The fits use N ≥ {fits['n_min']:,}.",
        table(["N", "Forward (ms)", "Peak memory (MiB)", "Preprocessing (ms)"],
              [[r["N"], f(r["chunked"]["ms"]), f(r["chunked"]["peak_mb"]), f(r["prep_ms"])] for r in d.sc["rows"]]),
        table(["Quantity", "Exponent"], [[label, f(fits[key],6)] for label,key in
              [("Forward time α","time_alpha"),("Peak memory β","mem_beta"),("Preprocessing time α","prep_alpha"),
               ("Total time α","total_alpha")]]),
        f"The peak includes active and cached memory for the watchdog measurement. The watchdog recorded {d.sc['_meta']['guard_peaks']['mlx_peak_gb']:.3f} GiB.",
        f"The limit is {dev['limit']} GiB. The MLX cache limit is {dev['cache']:g} GiB.",
        "The original estimate fields had an extra conversion to GiB. The corrected estimates do not change the measured peaks or the fits.",
        "## Benchmark D",
        "The target has no marked pairs. The JSON file uses null for the undefined recovery ratio.",
        f"The target dimension is {d.f1['_meta']['dim']}. The squared distance matrix has rank {fl['rank_sq']:g}. The time limit is {fk['budget_s']:g} s.",
        table(["Method","Relative distance error","Relative squared distance error"],
              [["Rank bound","—",f(fl["rigorous_sq_floor"],6)],["SMACOF",f(fl["smacof_dist"],6),f(fl["smacof_sq"],6)]] +
              [[name,f(r["test"]["dist"],6),f(r["test"]["sq"],6)] for name,r in
               [("Dense after MDS",d.f1["Dense"]),("GMT-Full v1",d.f1["GMT-Full"]),("BMH-Full",d.fb),("KBC-Full",fk)]]),
        table(["Stage","Relative distance error"], [[stage,f(err,6)] for stage,err in zip(fk["stages"]["labels"],fk["stages"]["rel_dist"])]),
        "## Development check",
        f"The initial schedule uses {dev['warmup']} steps. Cosine decay reduces the rate to {dev['final_fraction']:.1%} of its maximum.",
        f"The exponential moving average has a maximum coefficient of {dev['ema']}. The highest validation agreement occurs at step {dev['best_step']}.",
        table(["Time (s)", "Step", "Validation agreement", "Validation RMSD"], dev["validation"]),
        "## Reproduction",
        "The input files are `results/kbc_*.json`. The source hashes are in `results/kbc_code_lock/sha256_before_runs.txt`.",
        "```bash\n./reproduce_kbc.sh\n```",
    ]
    (ROOT / "RESULTS_KBC.md").write_text("\n\n".join(lines)+"\n")
    print(f"{passed}/{len(gates)} PASS")
    for row in gates:
        print(row[0], "PASS" if row[-1] else "FAIL", row[3])


if __name__ == "__main__":
    main()
