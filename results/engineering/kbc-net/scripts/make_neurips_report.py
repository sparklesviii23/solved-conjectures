"""Generate the validation report. Vlad-Andrei Pomirleanu."""
import json,re
from pathlib import Path
from decimal import Decimal
root=Path("results")
def read(k):
    return json.loads((root/(k+".json")).read_text())
def table(header,rows):
    return "\n".join("| "+" | ".join(map(str,row))+" |" for row in [header,["---"]*len(header),*rows])
def verdict(flag):
    return "PASS" if flag else "FAIL"
protocol=read("protocol")
ref=read("sensitivity")
gpu=read("parity_cuda")
inv=read("invariants_cuda")
solver=read("solver_control")
verify=read("verification")
ledger=read("modal_ledger")
test=read("test_summary")
checks=read("final_checks")
split=read("split_check")
limit=protocol["threshold"]
sizes=list(map(str,protocol["sizes"]))
assert list(gpu)==sizes
passed=all(max(*r["outputs"].values(),*r["gradients"].values())<limit for r in gpu.values())
assert not passed
rows=[]
for n in sizes:
    entry=gpu[n]
    g=entry["gradients"]
    rows.append([n,*[f"{entry['outputs'][k]:.7g}" for k in protocol['outputs']],f"{max(g.values()):.7g}",
                 f"{sum(x>=limit for x in g.values())}/{len(g)}",verdict(entry["passed"])])
proof=[]
for n in sizes:
    for label,entry in ref[n].items():
        if label=="one_ulp":continue
        w=entry["witness"]
        bound=abs(w["left"]-w["right"])/w["norm_sum"]
        assert bound==w["minimum_common_error"]
        proof.append([n,label,entry['parameter'],w['index'],f"{entry['X']:.6g}",f"{entry['gradient']:.6g}",f"{bound:.6g}"])
initial=read("attempt1/invariants_cuda")
m=inv['3_sample_modes']
design=read("design")
data=read("benchmarks")
public=read("public")
scale=read("scaling")
rev=design["acceptance"]
pair=[r["outputs"][k] for r in gpu.values() for k in ("dP","dE")]
forward=[r["outputs"][k] for r in gpu.values() for k in ("X","distances")]
repeat=[v["gradient"] for g in ref.values() for k,v in g.items() if k.startswith("repeat")]
ok=max(pair)<rev["pair"] and max(forward)<rev["forward"] and test["passed"]==rev["invariants"]
def value(x,n=4):
 if x is None:return "—"
 return f"{x:,.{n}f}"
def metric(g,key):
 if key not in g:return "—"
 v=g[key]; n=6 if key=="overlap" else 2 if key in ("latency_ms","peak_mib","steps") else 4
 return value(v["mean"],n)+(" ± "+value(v["sd"],n) if v["sd"] is not None else "")
def bench(k,cols):
 return table(["Method","Seeds"]+list(cols.values()),[[name,len(g["seeds"])]+[metric(g,key) for key in cols] for name,g in data[k].items()])
def span(x):return f"{min(x):.6g} to {max(x):.6g}"
def best(k,key,maximize=False):
 return (max if maximize else min)(data[k],key=lambda name:data[k][name][key]["mean"])
def finalrow(label):
 return scale['rows']['A100/'+label+'/FP32'][-1]
largest=finalrow('KBC-Net')
sparse=finalrow('EGNN')
matched=next(q for q in scale['comparisons'] if 'paired' in q)
ra=data['M4_A']
lines=["# KBC-Net evaluation","Vlad-Andrei Pomirleanu",
 f"**Revised parity — {verdict(ok)}. Original parity — {verdict(passed)}. CUDA invariants — {verdict(test['passed']==test['total'])}.**",
 "## Main results",
 f"{best('L4_A','agreement',True)} has the highest mean distance agreement on the L4. {best('M4_A','agreement',True)} leads on the M4 Pro. {best('M4_A','rmsd')} has the lowest mean RMSD on the M4 Pro. {best('L4_A','rmsd')} leads on the L4.",
 f"At N = {matched['N']:,}, KBC-Net is {matched['speedup']:.2f} times as fast as Dense on the same A100. The forward pass uses {matched['saved_pct']:.2f}% less peak memory.",
 f"At N = {largest['N']:,}, the A100 forward pass takes {largest['ms']/1000:.3f} s for KBC-Net and {sparse['ms']/1000:.3f} s for EGNN. The corresponding peak allocations are {largest['peak_bytes']/1e9:.3f} GB and {sparse['peak_bytes']/1e9:.3f} GB.",
 "KBC-Net has the lowest mean falsifier error. Its peak training memory on the L4 exceeds that of each comparison method.",
 f"The primary comparisons contain {checks['cases']} seed results. The final CUDA rerun passed the revised gate. The original gradient test remains a failure.",
 f"None of the methods recovered a long-range pair on the RNA test set. There were {split['eligible_pairs']} eligible pairs across {split['eligible_cases']} cases.",
 "KBC-Net has the highest mean distance agreement on the experimental RNA set. It also has the smallest QM9 bond error. It does not have the lowest mean RMSD on either public set.",
 "## Approval and numerical limits",
 "The revised criterion received approval after the first parity results. It retains the CUDA invariants and changes the numerical limits. Gradient disclosure replaces the gradient threshold.",
 f"The pair distance errors range from {span(pair)}. The new limit is {rev['pair']:g}. The coordinate and all-pair errors range from {span(forward)}. The new limit is {rev['forward']:g}.",
 f"The maximum gradient errors on repeated MLX runs range from {span(repeat)}. The original limit was {limit:g}. The limits for a common gradient are incompatible for the measured repeat pairs.",
 "The regularized pivot inverse is sensitive to rounding in the CPU control. This control does not isolate every source of error on CUDA.",
"## Validation protocol",
f"The comparison uses the first valid example of each size in the validation set. Both implementations use the same checkpoint and inputs. The spectral probes are identical.",
f"The precision is {protocol['dtype']}. The original limit for each tensor was strictly below {limit:g}.",
"Each error is the maximum absolute difference divided by the maximum absolute reference value. A zero reference requires exact equality.",
"X gives the coordinates without alignment. The pivot and edge columns give the predicted distances. The next column uses all coordinate pairs.",
table(["N","X","Pivot","Edge","All pairs","Maximum gradient error","Failed gradients","Original verdict"],rows),
"Each gradient uses the full training objective. The comparison uses the same preprocessed tensors. It does not certify preprocessing parity.",
"## Reference repeatability",
"The checkpoint and all input arrays are identical across the repeat runs. The coordinates agree. The gradients vary.",
"Let a and b be two measured reference gradients. The triangle inequality gives a lower bound for the larger relative error of any common candidate.",
"$$\\frac{|a_j-b_j|}{\\lVert a\\rVert_\\infty+\\lVert b\\rVert_\\infty}.$$",
table(["N","Repeat","Tensor","Flat index","X error","Gradient error","Lower bound"],proof),
"The bounds apply to these pairs of measurements. They do not exclude agreement with a single frozen reference. They do not explain the forward error.",
"The file `results/sensitivity.json` contains the scalar values and norm sums. A separate control increases each input feature by one representable step.",
"## Solver control",
"The CPU control uses the reference distances, weights, support and probes. It bypasses the pair operations. The first spectral coordinates already exceed the limit.",
table(["N","Pivot error","Edge error","Spectral coordinate error","Final coordinate error"],[[n,solver[n]["dP"],solver[n]["dE"],f"{solver[n]['stages'][0]:.7g}",f"{solver[n]['X']:.7g}"] for n in sizes]),
table(["N","Pivot inverse error","Centered product error"],[[n,solver[n]["pivot_inverse"],solver[n]["centered_product"]] for n in sizes]),
"The control does not measure CUDA performance. The file `results/solver_control.json` contains the intermediate errors.",
"## CUDA invariants",
f"The initial run passed {test['initial_passed']} of {test['total']} tests. A projection matrix remained on the host. The sample decomposition took {initial['3_sample_modes']['ms_at_N_max']:.4f} ms.",
f"The revised implementation places the projection matrix on the input device. Parallel threads share each Jacobi rotation. The decomposition took {m['ms_at_N_max']:.4f} ms at N = {m['N']:,}. The limit is {m['ms_threshold']:g} ms.",
f"The final run passed {test['passed']} of {test['total']} tests on {test['device']}. The file `results/invariants_cuda.json` contains the measurements.",
table(["Group","Result"],[[k,"PASS"] for k in inv] if test["passed"]==test["total"] else []),
]
lines+=["## Benchmark A",
 f"The time budget is {design['budgets']['A']} s per seed. The fixed splits contain "+", ".join(f"{v['count']} {s}" for s,v in design["splits"]["A"].items())+" cases.",
 "Each entry gives the mean and sample standard deviation over seeds. The unit of observation is the seed. A single run has no error estimate.",
 "The benchmark uses orthogonal Kabsch alignment with reflections. Near-pair recovery uses the middle vertices of the marked segments. Latency includes coordinate recovery. It excludes preprocessing.",
 "The Dense and Pairmixer implementations predict distances. Classical multidimensional scaling gives their coordinates. Pairmixer retains triangle products and transitions. It removes triangle attention.",
 "The EGNN uses chain edges, chords, sample correlations and dynamic neighbors. Its initial coordinates form a helix. The correlation search uses blocked exact products. Its preprocessing cost can grow quadratically.",
 "The baselines use Adam with a warm-up schedule. KBC-Net also uses cosine decay and exponential weight averaging. Equal training time does not imply equal update counts.",
 "The KBC-Net figures for Metal use the archived runs. The comparison also reuses the archived BMH-Net runs and the first GMT-v1 run. The file `frozen.json` identifies each source.",
 "The implementations follow the [Pairmixer ablation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b7fd4aa7246ccfe46e61b52884bf1d11-Abstract-Conference.html) and the [EGNN update](https://proceedings.mlr.press/v139/satorras21a.html). These are task adaptations."]
for chip in ("M4","L4"):
 k=chip+"_A"
 lines+=["### "+chip,bench(k,dict(rmsd="RMSD",agreement="Agreement",contacts="Recovery",overlap="Overlap (%)",latency_ms=f"Latency at N = {max(protocol['sizes'])} (ms)",peak_mib="Peak (MiB)",steps="Updates"))]
 if 'KBC-Net' in data[k] and 'Dense' in data[k]:
  a,b=[data[k][name] for name in ('Dense','KBC-Net')]
  if b["overlap"]["mean"]:lines.append(f"The ratio of mean Dense overlap to mean KBC-Net overlap is {a['overlap']['mean']/b['overlap']['mean']:,.2f}.")
lines+=["![Benchmark A](figures/fig2_symmetric_baselines_benchA_light.png)","## Metric falsifier"]
f=design['thresholds']['floors']
lines += [f"The squared target distances have rank {f['rank_sq']:g}. The training budget is {design['budgets']['D']} s per seed.",
 f"D1 requires a relative squared-distance error of at least {f['rigorous_sq_floor']:.6f}. D2 limits the distance error to {design['thresholds']['near']} times the SMACOF reference of {f['smacof_dist']:.6f}.",
 "D3 requires a lower mean error than the corresponding Dense mean after coordinate recovery. The table also gives the original comparison with the frozen Dense run. A method cannot improve on itself in the same comparison.",
 "The SMACOF value is a numerical reference. Its global optimality has no certificate. The archived GMT-v1 and BMH-Net results have a single seed."]
for chip in ("M4","L4"):
 lines+=["### "+chip,table(["Method","Seeds","Relative distance error","Relative squared error","D1","D2","D3","D3 vs frozen Dense"],
 [[name,len(g['seeds']),metric(g,'dist'),metric(g,'sq'),*[verdict(x) if x is not None else 'Self' for x in g['verdicts']],verdict(g['dist']['mean']<design['thresholds']['dense'])] for name,g in data[chip+'_D'].items()])]
lines+=["![Falsifier and resource comparisons](figures/fig4_falsifier_and_pareto_light.png)","## Public data",
 "Both tests use the L4. The time limit excludes data preparation, validation and test scoring. The comparisons use proper rotations. All coordinates and distances use ångströms.",
 "The input fields use Gaussian samples from the regularized graph Laplacian. Independent Gaussian noise perturbs each field. No feature uses a target coordinate. The sequence graph determines the RNA samples. Bond order determines the QM9 graph weights.",
 "### Experimental RNA",
 "The [RCSB search](https://search.rcsb.org/) supplies the identifiers. The first experimental model must contain both C4′ and C1′ coordinates at every position. C4′ is the target.",
 f"The search retained {split['structures']} structures against a target of approximately {checks['requested_rna']}. The maximum resolution value is {split['max_resolution']} Å.",
 f"The split uses global sequence alignments. {public['alignment']} The largest cross-split identity is {public['identity_max']:.4%}. The file `data/pdb_rna_splits.json` lists the entries.",
 "The partition excludes conflicting structures. It also separates the length ranges. Sequence identity alone cannot guarantee independence at the family level.",
 "The chords maximize the weight of noncrossing canonical pairs from the sequence. The samples are synthetic. They do not come from an alignment or measured restraints.",
 "The TM column uses the fixed correspondence and the Kabsch fit. No search for the maximum TM-score occurs. Recovery pools the eligible long-range pairs. Other metrics average over structures.",
 "### Equilibrium coordinates",
 "The [QM9 archive](https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/gdb9.tar.gz) contains calculated equilibrium coordinates. These are computational targets.",
 "The [DeepChem loader](https://github.com/deepchem/deepchem/blob/master/deepchem/molnet/load_function/qm9_datasets.py) identifies the dataset. The file `data/mol3d_splits.json` gives the record numbers and scaffolds.",
 "The split excludes duplicate molecular graphs and empty scaffolds. The graph order and size filters restrict the evaluation population. Each scaffold occurs in one split only. The sample uses a size filter and a bounded source prefix.",
 "The scaffold counts are "+", ".join(f"{n} in {k}" for k,n in split['scaffolds'].items())+".",
 "The inputs encode element, degree and bond order. The sample field uses the full bond graph. The KBC sparse chord table uses a greedy matching. The fixed vertex order and sparse neighborhoods differ across methods."]
for task,cols in [('R1',dict(rmsd='RMSD',agreement='Agreement',tm='TM',contacts='Recovery',overlap='Clashes (%)',latency_ms='Latency (ms)')),('R2',dict(rmsd='RMSD',mae='Distance MAE',bond='Bond MAE',overlap='Overlap (%)',latency_ms='Latency (ms)'))]:
 g=public['splits'][task]
 lines+=["### "+task+" measurements",f"Each run uses {design['budgets'][task]} s. "+design['metrics'][task]+".",
 table(['Split','Cases','Minimum N','Maximum N'],[[k,v,*g['sizes'][k]] for k,v in g['counts'].items()]),bench('L4_'+task,cols)]
 if data['L4_'+task]:lines.append(f"{best('L4_'+task,'rmsd')} has the lowest mean RMSD.")
lines+=["![Public data](figures/fig3_real_public_benchmarks_light.png)","## Scaling",
 "Each process measures a synchronized forward pass after warm-up. The peak includes resident inputs and weights. The Metal guard counts active and cached buffers. CUDA uses peak allocated bytes.",
 "The step uses a quadratic output objective, backward propagation, gradient clipping and an Adam update. This diagnostic excludes validation. It does not measure a full training epoch.",
 "The comparison uses FP32 on all devices. The additional mixed-precision runs use FP16 on Metal and BF16 on CUDA. KBC-Net keeps the sensitive spectral calculations in FP32.",
 "The initial Metal half-precision optimizer produced nonfinite values. The repeat uses FP32 master weights and optimizer state. The original measurements remain in `results/half_initial/`.",
 "An allocation failure applies only to the tested size and implementation. A preflight limit prevents a launch. It gives no measured out-of-memory boundary.",
 f"The exponent is the least-squares slope on logarithmic axes for successful measurements at N ≥ {design['fit_min']:,}. A fit needs at least two sizes.",
 table(['Device / method / precision','Forward α','Preprocessing α','Memory β','Forward sizes','First forward OOM','First step OOM'],
 [[k,*[value(fit[metric]['exponent']) for metric in ('ms','prep_ms','peak_bytes')],', '.join(f'{n:,}' for n in fit['ms']['sizes']) or '—',*[next((f"{r['N']:,}" for r in scale['rows'][k] if r.get('stage')==stage and r['status']=='OOM'),'—') for stage in ('forward','step')]] for k,fit in scale['fits'].items()]),
 f"The Metal run uses a {checks['limits']['period_ms']} ms watchdog. The memory and cache limits are {checks['limits']['M4']} GiB and {checks['limits']['cache']} GiB.",
 "The Metal preprocessing times include host setup. The large forward measurements use a single timed sample. Timing uncertainty is unknown. The training methods, device libraries, allocation counters and kernels differ. The measurements do not identify a device-only speed advantage.",
 "The first A100 Dense measurement at the largest successful size exceeded its time limit. A longer run supplied the forward value. This row uses SXM4. The other A100 scaling rows use PCIe.",
 f"The largest A100 run uses a process allocation limit below {checks['limits']['A100']} GB. The KBC-Net forward pass completed. The training step hit the limit. The EGNN step completed.",
 "### Matched FP32 comparisons",
 "Speedup divides baseline time by KBC-Net time. Memory savings use the baseline peak as the denominator. A dash indicates missing paired measurements.",
 table(['Device','Baseline','N','Speedup','Memory savings (%)'],[[q['chip'],q['model'],f"{q['N']:,}",value(q.get('speedup')),value(q.get('saved_pct'))] for q in scale['comparisons']]),
 "The paired A100 repeat uses both implementations on the same allocation. The independent timings remain in the full scaling table.",
 table(["Baseline","Device","N","Baseline (ms)","KBC-Net (ms)","Baseline (GB)","KBC-Net (GB)"],[[q["model"],q["paired"][0]["device"],q["N"],*[value(x["ms"],3) for x in q["paired"]],*[value(x["peak_bytes"]/1e9) for x in q["paired"]]] for q in scale["comparisons"] if "paired" in q]),
 "![Device scaling](figures/fig1_cross_hardware_scaling_light.png)",
 "### Measured rows",
 "The file `scaling.json` includes the locked Metal reference and the current measurements. Each JSON row identifies its source file. The step column includes the optimizer update.",
 table(['Device / method / precision','N','Prep (ms)','Forward (ms)','Peak (GB)','Step (ms)','Status','Stage'],[[k,f"{r['N']:,}",value(r.get('prep_ms'),3),value(r.get('ms'),3),value(r['peak_bytes']/1e9 if 'peak_bytes' in r else None,3),value(r.get('step_ms'),3),r['status'],r.get('stage','—')] for k,rows in scale['rows'].items() for r in rows])]
def duration(j):
 if j.get('runtime_ns'):return str(Decimal(j['runtime_ns'])/Decimal('1e9'))
 return 'unavailable'
lines+=["## Cloud ledger",
table(["Application","Task","Device","Runtime (s)","Cost (USD)","Containers after exit"],[[j['app_id'],j.get('phase','validation'),j["gpu"],duration(j),j['billed_usd'],j.get('containers_after','pending')] for j in ledger["jobs"]]),
f"The public data job cost USD {checks['public_usd']}. Its limit is USD {checks['public_cap']}.",
 f"The provider report gives a total of USD {ledger['total_usd']}. The limit is USD {ledger['cap_usd']}. The final container count is {ledger['running_containers']}.",
"Runtime measures the function body. The interrupted application lost the local heartbeat. No exact function duration returned for that attempt. The ledger includes its provider charges.",
"The first CUDA invariant run failed. A diagnostic EGNN backward pass also failed during device recomputation. The timed EGNN implementation uses direct propagation. The cloud worker runs each method in a separate process.",
"## Reproduction",
f"The reference check covers {verify['sha256_before_runs']} locked files and {verify['protected_files_sha256']} protected files. The split digests are in `results/protocol.json`, `results/design.json` and `results/public.json`.",
"Use the saved validation arrays. A new export can change the reference gradients. The local report commands read existing measurements.",
'```bash\nsource env.sh\n"$PY" scripts/verify.py\n"$PY" scripts/aggregate.py\n.venv/bin/python scripts/check_public.py\n"$PY" scripts/figures.py\n"$PY" scripts/audit.py\n"$PY" scripts/make_neurips_report.py\n```',
"The following commands use the saved splits. The RCSB query is in `data/raw/pdb/query.json`. The two public manifests determine split membership. The cloud commands incur charges. Use an isolated copy for new measurements. Existing results prevent duplicate timed runs.",
'```bash\nsource env.sh\nbash scripts/apple.sh\nbash scripts/apple_scale.sh\nbash scripts/extend.sh\n.venv/bin/python scripts/cloud.py AD 13800\nbash scripts/queue.sh\n.venv/bin/python scripts/cloud.py pair80 1320\n.venv/bin/python scripts/cloud.py audit 240\n.venv/bin/python scripts/ledger.py\n```']
Path("RESULTS_NEURIPS.md").write_text("\n\n".join(lines)+"\n")
