"""Track 1: mine an atlas CSV for low-complexity lower envelopes and regime partitions (floating point, empirical).
Usage: python mine_atlas.py [path/to/atlas.csv]. Every 'law' printed here holds on the rows of the file only."""
import sys, json, itertools
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import linprog
from sklearn.tree import DecisionTreeRegressor, export_text
here = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parents[1]/"qutrit-lock-atlas"/"data"/"atlas_50.csv"
VH = (1 + 4*np.cos(np.pi/9))/6
INV = {"D_star": "triple_det_max", "C_bargmann": "bargmann_phase_coherence", "sigma_x": "x_std", "kappa_K": "kappa_K",
       "inradius_K": "inradius_K", "vol8_K": "vol8_K", "frame_potential": "frame_potential_E", "Z1": "gurvits_Z1", "Z2": "gurvits_Z2",
       "min_triple_max_amp": "min_triple_max_amp", "x_max": "x_max", "reducible_defect": "reducible_defect", "triple_det_min": "triple_det_min"}
TRANS = {"id": lambda z: z, "sq": lambda z: z*z, "sqrt": lambda z: np.sqrt(np.abs(z)), "log": lambda z: np.log(np.abs(z) + 1e-12), "inv": lambda z: 1/(np.abs(z) + 1e-9)}
def features(df):
    cols = {}
    for name, col in INV.items():
        if col not in df: continue
        z = pd.to_numeric(df[col], errors="coerce").to_numpy(float)
        for t, fn in TRANS.items():
            with np.errstate(all="ignore"): cols["%s(%s)" % (t, name) if t != "id" else name] = fn(z)
    return pd.DataFrame(cols, index=df.index)
def envelope(F, y, base, ref, names):
    """max sum(pred) s.t. pred = base + sum_k a_k (F_k - ref_k) <= y on every row. Returns coefficients and slack stats."""
    X = F[list(names)].to_numpy(float) - np.array([ref[n] for n in names])
    ok = np.isfinite(X).all(axis=1) & np.isfinite(y)
    X, yy = X[ok], y[ok]
    scale = np.abs(X).max(axis=0); scale[scale == 0] = 1; Xs = X/scale
    res = linprog(-Xs.sum(axis=0), A_ub=Xs, b_ub=yy - base, bounds=[(-1e6, 1e6)]*len(names), method="highs")
    if res.status != 0: return None
    a = res.x/scale; pred = base + X @ a; slack = yy - pred
    return dict(names=list(names), coef=a.tolist(), rows=int(ok.sum()), mean_slack=float(slack.mean()), max_slack=float(slack.max()), min_slack=float(slack.min()),
                min_bonus=float((pred - base).min()), share_bonus_nonneg=float(((pred - base) >= -1e-12).mean()))
def main():
    df = pd.read_csv(SRC); out = {"source": str(SRC), "rows": len(df), "columns": len(df.columns)}
    for c in ("v_true", "v_best_4subset", "v_best_3subset", "v_leakage_unrestricted", "n"): df[c] = pd.to_numeric(df[c], errors="coerce")
    nine = df[df["n"] == 9].copy(); out["rows_n9"] = len(nine)
    F = features(nine)
    hes = nine.index[nine["frame_id"] == "R01-000"]
    ref = {c: float(F.loc[hes[0], c]) if len(hes) else float(np.nanmedian(F[c])) for c in F}
    print("rows %d (n = 9: %d), columns %d; min v_true %.6f; min v_best_4subset %.6f" % (len(df), len(nine), len(df.columns), df["v_true"].min(), df["v_best_4subset"].min()))
    targets = {"v_true": (nine["v_true"].to_numpy(float), VH), "v_best_4subset": (nine["v_best_4subset"].to_numpy(float), 0.75)}
    out["envelopes"] = {}
    for tname, (y, base) in targets.items():
        singles = []
        for c in F:
            e = envelope(F, y, base, ref, [c])
            if e: singles.append(e)
        singles.sort(key=lambda e: e["mean_slack"])
        keep = [e["names"][0] for e in singles[:18]]
        pairs = []
        for a, b in itertools.combinations(keep, 2):
            if a.split("(")[-1].rstrip(")") == b.split("(")[-1].rstrip(")"): continue
            e = envelope(F, y, base, ref, [a, b])
            if e: pairs.append(e)
        pairs.sort(key=lambda e: e["mean_slack"])
        out["envelopes"][tname] = dict(base=base, singles=singles[:8], pairs=pairs[:8])
        print("\n== lower envelopes for %s >= %.6f + sum a_k (I_k - I_k(Hesse)), zero violations on %d rows" % (tname, base, singles[0]["rows"]))
        for e in singles[:4]: print("   1-inv  %-28s a=%+.5g  mean slack %.5f  min bonus %+.5f" % (e["names"][0], e["coef"][0], e["mean_slack"], e["min_bonus"]))
        for e in pairs[:5]: print("   2-inv  %-26s %-26s a=(%+.4g, %+.4g)  mean slack %.5f  min bonus %+.5f  bonus>=0 on %.0f%%" % (*e["names"], *e["coef"], e["mean_slack"], e["min_bonus"], 100*e["share_bonus_nonneg"]))
    # regime tree on raw invariants
    raw = pd.DataFrame({k: pd.to_numeric(nine[v], errors="coerce") for k, v in INV.items() if v in nine}).fillna(-1)
    tree = DecisionTreeRegressor(max_depth=3, min_samples_leaf=20, random_state=0).fit(raw, nine["v_true"].fillna(nine["v_true"].median()))
    leaf = tree.apply(raw); strat = {"3-label": "v_best_3subset", "4-label": "v_best_4subset", "pair36": "v_pair36_relabel", "polar84 relabel": "v_polar84_relabel"}
    print("\n== depth-3 regime tree on exact invariants (target v_true)"); print(export_text(tree, feature_names=list(raw.columns), decimals=4))
    regimes = []
    for l in sorted(set(leaf)):
        sub = nine[leaf == l]; best = {k: float(pd.to_numeric(sub[v], errors="coerce").min()) for k, v in strat.items() if v in sub}
        r = dict(leaf=int(l), count=len(sub), min_v_true=float(sub["v_true"].min()), min_v_best_4subset=float(sub["v_best_4subset"].min()),
                 min_v_best_3subset=float(sub["v_best_3subset"].min()), three_label_pass_share=float((sub["v_best_3subset"] >= 0.75).mean()),
                 four_label_pass_share=float((sub["v_best_4subset"] >= 0.75).mean()), worst_case_by_strategy=best)
        regimes.append(r); print("   leaf %2d: %3d rows  min v_true %.5f  min 4-label %.5f  min 3-label %.5f  3-label passes %.0f%%  4-label passes %.0f%%" % (l, r["count"], r["min_v_true"], r["min_v_best_4subset"], r["min_v_best_3subset"], 100*r["three_label_pass_share"], 100*r["four_label_pass_share"]))
    out["regimes"] = regimes; out["tree"] = export_text(tree, feature_names=list(raw.columns), decimals=6)
    # thin zones
    D = pd.to_numeric(nine["triple_det_max"], errors="coerce"); zones = {}
    for lo, hi in ((0.36, 0.38), (0.38, 0.40), (0.40, 0.42), (0.42, 0.44), (0.44, 0.50), (0.50, 0.70), (0.70, 1.01)):
        m = (D >= lo) & (D < hi); zones["D_star in [%.2f, %.2f)" % (lo, hi)] = dict(count=int(m.sum()), min_v_true=float(nine.loc[m, "v_true"].min()) if m.any() else None, min_4=float(nine.loc[m, "v_best_4subset"].min()) if m.any() else None)
    low4 = nine["v_best_4subset"] < 0.80; kap = pd.to_numeric(nine["kappa_K"], errors="coerce")
    zones["v_best_4subset < 0.80"] = dict(count=int(low4.sum())); zones["v_best_4subset < 0.785"] = dict(count=int((nine["v_best_4subset"] < 0.785).sum()))
    zones["kappa_K >= 5"] = dict(count=int((kap >= 5).sum()), min_v_true=float(nine.loc[kap >= 5, "v_true"].min()) if (kap >= 5).any() else None)
    zones["v_true within 0.002 of Hesse"] = dict(count=int((nine["v_true"] < VH + 0.002).sum()))
    zones["n = 8 rows"] = dict(count=int((df["n"] == 8).sum())); zones["n <= 7 rows"] = dict(count=int((df["n"] <= 7).sum()))
    out["zones"] = zones; print("\n== sampling density"); [print("   %-32s %s" % (k, v)) for k, v in zones.items()]
    (here/"mine_results.json").write_text(json.dumps(out, indent=1))
if __name__ == "__main__":
    main()
