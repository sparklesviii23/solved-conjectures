"""Track 1 (floating point, empirical): the three-label-failing island in atlas_10k.csv."""
import sys, json
from itertools import combinations
from pathlib import Path
import numpy as np, pandas as pd
here = Path(__file__).resolve().parent; atlas = here.parent/"qutrit-cyclic-atlas"
d = pd.read_csv(atlas/"data"/"atlas_10k.csv"); VH = (1 + 4*np.cos(np.pi/9))/6
fail = d[d.v_best_3subset < 0.75]; ok = d[d.v_best_3subset >= 0.75]
print("rows %d; three labels fail on %d, pass on %d; four labels fail on %d" % (len(d), len(fail), len(ok), int((d.v_best_4subset < 0.75).sum())))
print("failing rows by zone:", fail.zone.value_counts().to_dict())
cols = ["triple_det_max", "triple_det_min", "min_triple_max_amp", "cone_weight_min", "cone_weight_max", "kappa_K", "x_max", "x_std", "bargmann_phase_coherence", "v_true", "v_best_3subset", "v_best_4subset", "v_leakage_unrestricted"]
box = pd.DataFrame({"fail_min": fail[cols].min(), "fail_max": fail[cols].max(), "pass_min": ok[cols].min(), "pass_max": ok[cols].max()})
print(box.round(6).to_string())
Dsep = fail.triple_det_max.max(); print("\nlargest D_* among failing rows: %.6f" % Dsep)
print("rows with D_* >  that value: %d, all pass by construction; smallest D_* among passing rows: %.6f" % (int((d.triple_det_max > Dsep).sum()), ok.triple_det_max.min()))
for cut in (0.45, 0.5, 0.55, 0.6, 0.65, 0.70037):
    m = d.triple_det_max >= cut; print("   D_* >= %.5f: %5d rows, three labels fail on %d, min three-label value %.5f" % (cut, int(m.sum()), int((d[m].v_best_3subset < 0.75).sum()), d[m].v_best_3subset.min() if m.any() else np.nan))
lo = d.triple_det_max < Dsep + 1e-12
print("overlap zone D_* in [%.4f, %.4f]: %d passing rows and %d failing rows" % (ok.triple_det_max.min(), Dsep, int((ok.triple_det_max <= Dsep).sum()), len(fail)))
amp_sep = fail.min_triple_max_amp.min(); print("smallest min_triple_max_amp among failing rows: %.6f ; rows below it: %d (all pass)" % (amp_sep, int((d.min_triple_max_amp < amp_sep).sum())))
# e_3(c): regenerate the frames of the failing rows from their seeds
sys.argv.append("--smoke"); sys.path.insert(0, str(atlas/"modal")); import expand_atlas_cpu as E
seedmap = {fid: (zone, seed) for fid, zone, seed in E.plan(10000)}
e3 = []; best_triple = []
for fid in list(fail.frame_id) :
    zone, seed = seedmap[fid]; Y = E.make_frame(zone, seed); c = np.linalg.norm(Y, axis=1)**2
    e3.append(sum(c[i]*c[j]*c[k] for i, j, k in combinations(range(len(c)), 3)))
e3 = np.array(e3); print("\ne_3(c) on the failing island: min %.5f max %.5f  (equal weights give 84/27 = %.5f; identity sum c_i c_j c_k D_ijk = 1 forces e_3 >= 1/D_* )" % (e3.min(), e3.max(), 84/27))
print("   1/D_* on the island: min %.4f max %.4f ; e_3 * D_* min %.4f" % ((1/fail.triple_det_max).min(), (1/fail.triple_det_max).max(), (e3*fail.triple_det_max.to_numpy()).min()))
print("four-label value on the island: min %.6f, 1%% quantile %.6f ; v_true min %.6f" % (fail.v_best_4subset.min(), fail.v_best_4subset.quantile(0.01), fail.v_true.min()))
json.dump(dict(rows=len(d), fail=len(fail), D_sep=float(Dsep), box=box.round(8).to_dict(), e3_min=float(e3.min()), e3_max=float(e3.max())), open(here/"island.json", "w"), indent=1)
