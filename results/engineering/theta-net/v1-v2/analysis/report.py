# (c) 2026 Vlad-Andrei Pomirleanu
"""Produce reproducible tables directly from the checked run records."""

from pathlib import Path
from statistics import mean
from inputs import AUTHOR, SETS
from outcomes import LABELS, VARIANTS, ENGINES
from register import LINEAGE, PUBLIC, METHODS, ORDERS, RIBBONS, ABLATIONS, THETA, V1
from funnel import STAGES, EXTRA

LOCK = "results/theta_v2_code_lock/sha256_before_runs.txt"
FILE = "results/theta_v2_measurements.json"
VERIFY = "./verify_release.py --replay"
CHAINS = ("R1", "Scratch")
STAGE_NAMES = dict(proposals="1 · Geometric support",live="2 · Live support",
                   plaques="3 · Recruited patches",reached="4 · Imposed and below 8 Å",
                   final="5 · All pairs below 8 Å",imposed="Imposed on selected sheet",
                   coaxial="Weld support",via_weld="Welds below 8 Å",
                   via_plaques="All recruited pairs below 8 Å")


def label(k):
    return LABELS.get(k,VARIANTS.get(k,k))


def f(x,n=5):
    if x is None:
        return "—"
    if 0 < abs(x) < .5*10**(-n):
        return f"{x:.3e}"
    return f"{x:,.{n}f}"


def exact(x):
    return f"{x:,}" if isinstance(x,int) else f"{x:.10g}"


def pct(x):
    return f(100*x,2)+"%"


def bounds(ci):
    left,right,used = ci
    return "["+f(left)+", "+f(right)+"]"+("" if used==5000 else f" ({used:,})")


def table(head,rows):
    lines = ["| "+" | ".join(head)+" |","|:---|"+"---:|"*(len(head)-1)]
    for row in rows:
        if len(row)!=len(head):
            raise ValueError("Table columns")
        lines.append("| "+" | ".join(map(str,row))+" |")
    return "\n".join(lines)


def metric(d,t,k,m=THETA):
    return d["rankings"][t][k][m]["mean"]


def estimate(d,t,k,m=THETA,n=5):
    v = d["rankings"][t][k][m]
    value = f(v["mean"],n)
    return value+(" ± "+f(v["sd"],n) if v["sd"] is not None else " (1 run)")


def section_counts(d):
    return table(["Check set","Pass","Fail"],(
        [k,r["PASS"],r["FAIL"]] for k,r in d["counts"].items()))


def summary(d):
    v = d["verdicts"]
    g = d["grid"][THETA]
    point = g["32768"]
    chain = d["ribbons"]["32768"]
    p = d["phase"]["summary"]
    lines = []
    for t in CHAINS:
        r = d["contacts"][t+"_grouped"][THETA]
        a = d["funnels"][t]["group"]
        lines.append(f'{label(t)} had {r["hits"]:,} grouped hits from {r["calls"]:,} calls. '
                     f'The conditional expectation was {f(r["uniform_hits"],2)}. '
                     f'{a["reached"]["hits"]} hits belonged to imposed dipoles. '
                     f'{a["via_weld"]["hits"]} hits belonged to coaxial welds.')
    return [
        f'The implementation contains {d["criteria"]["total"]:,} trainable parameters and registered numeric controls in total. '
        f'The qualification used {p["tests"]:,} successful tests and {p["directional"]} directional comparisons. '
        f'The largest output and gradient errors were {p["max_output"]:.4e} and {p["max_gradient"]:.4e}.',
        f'The mean A RMSD was {f(metric(d,"A","rmsd"))} with rank {v["A_rank"]["value"]} of 12. '
        f'The mean A agreement was {f(metric(d,"A","agreement"))}. '
        f'The D relative distance error was {f(metric(d,"D","dist"))}.',
        *lines,
        f'The proper R1 RMSD was {f(metric(d,"R1","rmsd"),3)} Å. '
        f'Agreement was {f(metric(d,"R1","agreement"))}. The reflection fractions were '
        f'{pct(metric(d,"R1","reflected"))} for R1 and {pct(metric(d,"Scratch","reflected"))} for R1-Scratch. '
        f'The R2 proper RMSD and bond MAE were {f(metric(d,"R2","rmsd"))} Å and {f(metric(d,"R2","bond"))} Å.',
        f'At order 32,768 the graph took {f(point["prep_ms"],2)} ms to prepare, '
        f'{f(point["ms"],2)} ms to evaluate and {f(point["step_ms"],2)} ms per optimizer update. '
        f'Peak active memory during the update was {f(point["step_peak_bytes"]/1.e9,3)} GB. '
        f'The 131,072-site update used {f(g["131072"]["step_peak_bytes"]/1.e9,3)} GB. '
        f'The 262,144-site evaluation used {f(g["262144"]["peak_bytes"]/1.e9,3)} GB.',
        f'The four-sheet pipeline took {f(chain["ms"],2)} ms at order 32,768. '
        f'The selected boundary distance was {f(chain["distances"][chain["sheet"]],3)} Å. '
        f'The number of nonbonded clashes per site was {f(chain["clash_fraction"],7)}.',
    ]


def checks(d):
    lines = ["## Decision register",
             "Each comparison uses the unrounded value. The design objectives have separate rows. "
             "A failed performance check remains in the record. The inventory and replay checks test reproducibility."]
    for name in d["counts"]:
        lines += ["### "+name,table(["Quantity","Value","Rule","Limit","Result"],(
            [x["text"],exact(x["value"]),x["operator"],exact(x["limit"]),x["verdict"]]
            for x in d["verdicts"].values() if x["section"]==name))]
    return lines


def protocol(d):
    c = d["criteria"]
    s = d["splits"]["parts"]
    x = d["execution"]
    return [
        "## Protocol and sample units",
        f'The host was an Apple M4 Pro with MLX {x["mlx"]}. The fits used FP32. '
        'Each fit ran in a separate process under an exclusive file lock. The clock included synchronized transfers, '
        'forward evaluation, the loss, reverse propagation, gradient clipping, the Adam update and the exponential moving average. '
        'Preparation and validation had separate clocks. The budget ended at the first complete step at or after the stated limit.',
        table(["Task","Train","Validation","Test","Distinct test inputs","Test order","Seconds per seed"],(
              [label(t),s[t]["train"]["count"],s[t]["val"]["count"],s[t]["test"]["count"],
               s[t]["test"]["distinct"],f'{s[t]["test"]["min"]}–{s[t]["test"]["max"]}',c["budgets"][t]]
              for t in SETS)),
        "An observed input defines a group. For the two sequence tasks only the four symbols define this input. "
        "All conformations of one input use the same predicted coordinates. "
        "The training groups were assigned to five folds within each length stratum. "
        "The short stratum ends at 85 sites. Training and validation records were available before enrollment. "
        "The archive readers skipped every held-out example before deserialization until enrollment.",
        "A preliminary metadata check parsed the separate Scratch assignment manifest. "
        "Its opening text displayed several held-out identifiers and symbol strings. "
        "No coordinate record was exposed. No displayed string entered a model or calibration decision. "
        "The final reader also gates assignment manifests on the verified inventory. "
        "The boundary evidence establishes archive isolation. It does not establish complete blindness to sequence metadata.",
        f'The model has {c["params"]:,} trainable scalars. The register adds {c["total"]-c["params"]:,} numerical controls. '
        'Each method has its original evaluation budget. A single historical run has no estimate of dispersion. '
        'Only methods with published records for the specified task enter the comparison.',
        "The numerical controls were fixed before the timed runs. Training of the auxiliary states, "
        "regressions on training examples and selection of the controls were separate development costs. "
        "The release replay reconstructs the six axis, 29 pair and 16 bond response coefficients using nine "
        "archived states and the corresponding training observations. It also recovers the 12 spectral terms from D training data. "
        "The separate finite-state comparison uses a saved D state from a failed development trial.",
        table(["Register entry","Scalars"],([k.replace("_"," "),v] for k,v in c["calibration_scalars"].items())),
        "The checkpoint rule uses the earliest optimum on validation data. "
        "For A the objective is agreement minus 0.034 times RMSD. "
        "For each ribbon task it is agreement minus 0.0025 times RMSD minus 0.018 times the reflection fraction. "
        "D minimizes the relative distance error. R2 minimizes RMSD plus four times bond MAE.",
        "The A fit allows an orthogonal alignment. The two sequence tasks and R2 require a proper rotation. "
        "A reflection is recorded when the unconstrained optimum has negative determinant. "
        "Agreement is the mean of four fractions over true distances below 15. The absolute error limits are 0.5, 1, 2 and 4. "
        "The geometric units for the ribbon and bond tasks are ångströms. A uses its reference length unit. "
        "The D errors are dimensionless Frobenius ratios.",
        f'The measured training clock was {f(x["training_seconds"],3)} s over {x["trials"]} fits. '
        f'The {x["processes"]} processes took {f(x["process_seconds"],3)} s in total. '
        f'In the registered schedule the largest sampled sum of resident, active and cached bytes was {x["combined_peak"]:,}. '
        'Memory values in GB use 10⁹ bytes. The limit was 10.5 GB. The guard stops the run above 9.5 GB. The scaling runs limited the cache to 250 MB.',
        'Four earlier development runs exceeded the combined limit. The guard stopped each run. '
        'The samples were 10,714,600,512, 10,530,108,458, 10,506,548,473 and 10,545,982,539 bytes. '
        'The interruption record in `protocol/limits.json` gives the resident and device terms. '
        'No stopped trial entered the schedule. The 5 ms sample interval permits short unobserved peaks.',
    ]


def sensitivities(d):
    records=d["folds"]
    stress=records["refine7"]["pivot_study"]
    levels=zip((0.,.1,.5,1.,0.),(.002,.002,.002,.002,.02),
               stress["same_mask"],stress["same_slots"],strict=True)
    broad=[]
    for key in ("extra5","spread128b"):
        z=records[key]["pivot_study"]
        for k,name in (("same_mask","Common edges"),("same_slots","Common width")):
            row=z[k]
            broad.append([key,name,row["count"],row["passed"],f(row["minimum"],3),f(row["median"],3),
                          f(row["peak"],3)])
    rows=[]
    for key in ("longtiles11","longtiles12","longtiles14","longtiles15"):
        z=records[key]["stream"]
        for r in z["details"]:
            rows.append([key,f'{r["order"]:,}',"Staged" if r["staged"] else "Direct",r["directions"],
                         r["changed"],f'{r["worst"]:.5e}',f(z["combined"]/1.e9,3)])
    final=records["width1"]["outputs"]
    from development import tile_coverage
    coverage=tile_coverage(records)
    return [
        "### Sensitivity to model error",
        "These development tests have no independent integer enclosure. Each cell below gives the smallest "
        "flat to two-level error ratio for five feature seeds. Leakage multiplies the local feature component "
        "at an interface. The noise column scales the dense perturbation. The first comparison uses the same "
        "active edge set at both depths. The second gives both representations the same number of stored slots. "
        "Strong interface mixing and high noise gave ratios below the required factor of 2.5. "
        "The result at zero leakage does not extend to an arbitrary input.",
        table(["Leakage","Noise","Common edges","Common width"],
              ([a,b,f(c,3),f(e,3)] for a,b,c,e in levels)),
        "Two additional sets of seeds used zero leakage and a noise coefficient of 0.002. "
        "Their first runs informed development. The table gives repeated computations on the same seeds. "
        "A pass requires a ratio of at least 2.5.",
        table(["Record","Control","Cases","Pass","Minimum","Median","Maximum"],broad),
        "### Additional development checks of row widths",
        "The Graph A check covers all final leaf sizes from 1 to 63. Orders run from 4,097 through 4,159. "
        "The four-sheet check uses 4,097 and 4,160 sites, with one and 64 sites in the last leaf. "
        "Every test compares three tile widths with full-width evaluation. The maximum gradient error "
        "is over every tensor, order and width in the row.",
        table(["Record","Backend","Task","Orders","Comparisons","Changed bits","Gradient error","Combined GB"],
              ([q["record"],ENGINES[q["backend"]],label(q["family"]),q["orders"],q["comparisons"],
                q["bits"],f'{q["gradient"]:.5e}',f(q["bytes"]/1.e9,3)] for q in coverage)),
        "The following Metal runs used the large graph generator and an analytic coordinate target. "
        "The reference used a single interval over all rows. Direct differentiation kept the entire graph. "
        "Staged differentiation released the trunk before the geometric pullback. "
        "Each order used widths 64, 2,048 and 4,096. Order 8,193 also compared the staged calculation "
        "at full width with direct differentiation. Changed bits include the loss. "
        "The maximum combined memory in GB covers the complete record, including the reference.",
        table(["Record","Sites","Reference","Widths","Changed bits","Gradient error","Combined GB"],rows),
        "The separate forward test used all fields of a prediction. It compared each of the same three widths "
        "with the stated reference width. A full-width comparison at 262,144 sites lay outside the memory plan.",
        table(["Task","Sites","Reference width","Fields","Changed bits"],
              ([label(r["task"]),f'{r["order"]:,}',f'{r["reference"] or r["order"]:,}',r["fields"],r["changed"]]
               for r in final)),
    ]


def grouped_controls(d):
    use=d["criteria"]["config"]["window_period"]
    queries=d["groups"]["M4_R1"][THETA]
    extra=[]
    if use:
        extra=["### Interval use in each timed fit",
               "Counts for complete words and intervals refer to updates. Match counts compare the distinct "
               "intervals actually used with the observed sequences of complete validation and test inputs. "
               "The test comparison takes place after the source lock. These counts do not test partial sequence similarity.",
               table(["Seed","Complete","42","48","54","Distinct intervals","Validation matches","Test matches"],
                     ([key,*[v["intervals"]["counts"][str(k)] for k in (0,42,48,54)],
                       v["intervals"]["segments"],v["intervals"]["matches"]["val"],
                       v["intervals"]["matches"].get("test","—")] for key,v in sorted(queries.items())))]
    return [
        "### Training folds and separate validation",
        "The training controls used five grouped folds with seed zero. A separate fit on all training "
        "words evaluated the validation set. Each fit in `cv1200e.json` used 1,200 updates. "
        "The paired geometry studies `joint1.json` and `joint2.json` kept the state fixed for each set of "
        "interventions. The latter used the interval training states in `win1200a.json`. "
        "The short and medium strata meet at 85 sites. Internal windows have 45, 48 or 52 sites. "
        "The 5,000 resamples in `winboot1.json` kept the windows of each parent together. "
        "See the experimental record for the calibration values and differences. "
        "The timed R1 fit used an internally paired interval when available at every third update. "
        "R1-Scratch used complete words.",
        *extra,
    ]


def qualification(d):
    p = d["phase"]
    a = p["summary"]
    rows = []
    proof = []
    products = []
    graph_rank = []
    for engine,q in p["local"].items():
        tests = q["tests"]
        name = ENGINES[engine]
        v = q["v2"]
        rows.append([name,*[tests[k] for k in ("base","sigma","theta","v2")],sum(tests.values()),
                     q["scramble_cases"],q["subnormals"]["bit_errors"]])
        proof.append([name,v["word_errors"],v["stream_bits"],f'{v["reverse_gradient"]:.4e}',
                      f'{v["stream_gradient"]:.4e}',v["rank"]["minimum"],v["rank"]["product"]["exact_lower"],
                      v["rank"]["product"]["numerical_lower"],f(v["corridor"]["median"],3)])
        for graph in [v["rank"]["graph"],*v["rank"]["additional"]]:
            inside = graph["interior"]
            witness = graph["anchor"]
            graph_rank.append([name,graph["seed"],witness["exact_lower"],witness["numerical_lower"],
                               min(inside["local_counts"]),inside["kept"],inside["lower"]])
        for h in v["hierarchy"]+v["matched"]:
            bounds = h["enclosure"]["intervals"]
            products.append([name,h["seed"],f(h["flat"]),f(h["two_level"]),f(h["ratio"],3),
                             f(bounds["factor"]["lower_milli"]/1000,3),
                             f(bounds["computed"]["lower_milli"]/1000,3),
                             f'{max(h["scaled_inner_products"]):.3e}',f'{h["interpolation"]:.3e}',
                             f'{h["contracted"]:.3e}'])
    z = p["capacity_interval"]
    return [
        "## Qualification before the lock",
        table(["Backend","Base","Σ","Θ v1","Θ v2","Total","Target swaps","Subnormal errors"],rows),
        "The 23 files of the three inherited test suites have the same SHA-256 digests as the original source inventory. "
        "The exhaustive test covered both signs of each of the 8,388,607 nonzero FP32 subnormal significands per backend. "
        "The preparation checks compare raw output bits after replacement of the target coordinates. "
        "Nine additional tests per backend applied the same comparisons to R1 and Scratch intervals "
        "of 42, 48 and 54 symbols and to graph, R1 and Scratch inputs of 4,097 sites. "
        "These nine tests are in the test totals and separate from the target swap column.",
        table(["Backend","Shear words changed","Row bits changed","Shear gradient","Row gradient","Operator","Product exact","Product numerical","Corridor ms"],proof),
        "The row check used a 4,160-site graph and a 4,097-site four-sheet ribbon with tile sizes 64, 2,048 and 4,096. "
        "The table gives the worst error over both checks. The ribbon reference on MLX CPU used a full-width "
        "reverse pass with a boundary between the trunk and geometry to limit retained memory. "
        "The partial-leaf tests use 4,097 and 4,103 sites at the same three widths. "
        "The shear check included a four-layer direct reference, modular overflow and terminal reconstruction. "
        "The row derivative error divides the maximum absolute difference by the smaller of the two maximum absolute tensor values. "
        "The corridor time is the median after a warmup on a 10,000-symbol word.",
        f'The integer interval certificate for Sinkhorn row {z["row"]} has lower numerator `{z["lower"]}` '
        f'and upper numerator `{z["upper"]}` over denominator `{z["denominator"]}`. '
        'The cap test checks all rows after projection. The full integer endpoints are in the qualification record.',
        "### Planted products and rank",
        "The table gives relative Frobenius errors for order 2,048. Seeds 13, 29 and 79 use fixed pivots and identical "
        "active edges. Seeds 103, 107, 109, 113 and 127 use native pivoted Cholesky on features and a fixed budget of "
        "28 slots per row in both methods. Operators are drawn after pivot selection. "
        "The ratio is the flat error divided by the two-level error. The last three columns give the largest normalized "
        "inner product between scales, the active interpolation error and the restricted product error. "
        "Two lower bounds divide a lower flat error by an upper two-level error. Both use an independent integer "
        "enclosure of the real target product. The first uses exact products of stored factors. The second uses "
        "the computed FP32 product. Each lower bound rounds down to the nearest 0.001. "
        "At order 32,768 the first rank bound uses the global and leaf sum. "
        "The next two bounds include active residuals in the full triangle product. "
        "The integer test counts nonzero determinants of restricted blocks modulo 65,521. "
        "The numerical test counts singular values above 0.00001 times the largest restricted value in each channel. "
        "Both product bounds deduct up to 16 ranks for global terms. "
        "Neither experiment gives a uniform approximation guarantee for unobserved matrix entries.",
        table(["Backend","Seed","Flat","Two levels","Ratio","Factor lower","FP32 lower","Correlation","Interpolation","Contraction"],products),
        "### First triangle of the initialized Graph A model",
        "This test uses the first 32,768-site projection at three initializations. The first compression takes four "
        "anchor rows per leaf. The second keeps sixteen rows with no foreign residual per leaf. "
        "It includes the active residual inside each leaf. Each numerical cutoff refers to its own "
        "compression. The local count omits global and sparse terms. All counts take the minimum over four channels.",
        table(["Backend","Seed","Anchor exact","Anchor numerical","Local count","Interior rows","Interior bound"],graph_rank),
        *sensitivities(d),
        *grouped_controls(d),
        "### Directional parity",
        f'The common fitted state used {a["updates"]} updates, with {min(p["steps"].values())} updates per task. '
        f'The tests compared {a["tensors"]} parameter tensors. Each backend repeated each case {a["repeats"]} times. '
        f'The number of inconsistent signatures was {a["mismatches"]}. Each row reports the maximum of six directions.',
        f'The independent reconstruction repeated all {p["reconstruction"]["training_steps"]} updates and '
        f'compared the full training trace and final averaged state. A single additional pass per backend repeated '
        f'the {p["reconstruction"]["cases"]} combinations of state, input and backend. Across the saved weights, '
        f'outputs, losses and gradients, {p["reconstruction"]["arrays"]:,} arrays contained '
        f'{p["reconstruction"]["bytes"]:,} bytes. The changed byte count was '
        f'{p["reconstruction"]["changed_bytes"]}.',
        table(["State","Case","Output","Parameter gradient"],(
              [x["mode"],x["case"],f'{x["output"]:.5e}',f'{x["gradient"]:.5e}'] for x in d["parity_rows"])),
    ]


def accuracy(d):
    rows = []
    for m in LINEAGE:
        a = d["rankings"]["A"]["rmsd"][m]
        v = d["rankings"]["D"]["dist"][m]
        rows.append([label(m),a["rank"],estimate(d,"A","rmsd",m),estimate(d,"A","agreement",m),
                     estimate(d,"A","overlap",m),v["rank"],estimate(d,"D","dist",m),estimate(d,"D","sq",m)])
    lines = [
        "## Accuracy",
        "### A and D",
        "Values give the mean and sample standard deviation over available seeds. "
        "Ranks use the unrounded means. Lower RMSD and lower distance error have better ranks.",
        table(["Method","A rank","A RMSD","Agreement","Overlap","D rank","D distance","D squared distance"],rows),
    ]
    certs = d["groups"]["M4_D"][THETA]
    lines += [
        "Squared distances for points in three dimensions have rank at most five. "
        "The tail of the target singular spectrum bounds the relative squared-distance error from below. "
        "The bound concerns the squared-distance matrix only.",
        table(["Seed","Target rank","Mean lower bound","Smallest margin","Violations"],(
               [s,x["rank"],f(x["floor"],8),f(x["minimum_margin"],8),x["below_floor"]]
               for s,x in sorted(certs.items()))),
    ]
    for t in PUBLIC:
        lines += [
            "### "+label(t),
            table(["Method","Proper RMSD (Å)","Agreement","Distance MAE (Å)","Bond MAE (Å)","Reflections","Overlap"],(
                [label(m)]+[estimate(d,t,k,m) for k in ("rmsd","agreement","mae","bond","reflected","overlap")]
                for m in METHODS)),
        ]
    lines += [
        "### Selected states and clocked updates",
        "The seed table shows the total number of completed updates and the validation checkpoint used for scoring. "
        "The median and 95th percentile are calculated from each synchronized update trace.",
        table(["Task","Seed","Updates","Selected","Budget used (s)","Mean (ms)","Median (ms)","p95 (ms)","Validation score"],(
            [label(t),s,q["steps"],q["selection_step"],f(q["seconds"],3),f(q["step_mean_ms"],3),
             f(q["step_p50_ms"],3),f(q["step_p95_ms"],3),f(q["selection_value"],6)]
            for t in SETS for s,q in sorted(d["groups"]["M4_"+t][THETA].items()))),
        "### Paired uncertainty",
        "Each of 5,000 draws resamples the distinct observed inputs with replacement. All seeds, "
        "entries and method pairs for a sampled input remain together. Linear empirical quantiles at 2.5% and "
        "97.5% give a percentile interval. A difference is the Θ-Net v2 value minus the comparison value. "
        "A smaller error or reflection fraction favors Θ-Net v2 when this difference is negative. "
        "These intervals describe input sampling conditional on the fitted states. They do not measure variation over new training runs.",
    ]
    metrics = dict(A=("rmsd","agreement"),D=("dist","sq"),
        R1=("rmsd","agreement","reflected","hits","excess","f1","excess_f1","entry_hits","entry_excess"),
        Scratch=("rmsd","agreement","reflected","hits","excess","f1","excess_f1","entry_hits","entry_excess"),
        R2=("rmsd","bond","mae"))
    rows = []
    for t in SETS:
        q = d["uncertainty"][t]
        for k in metrics[t]:
            rows.append([label(t),q["inputs"],k.replace("_"," "),bounds(q["methods"][THETA]["intervals"][k]),
                        bounds(q["paired"][k])])
    lines += [table(["Task","Groups","Quantity","Θ-Net v2 interval","Difference from Θ-Net v1"],rows),
              "The unqualified hit, excess and F1 rows use grouped inputs. Excess subtracts the expectation "
              "at the observed call count. Each hit total pools all three seeds. The measurement record contains all paired differences."]
    return lines


def contact_row(name,q):
    return [name,q["hits"],q["calls"],q["pairs"],f(q["uniform_hits"],3),f(q["precision"]),
            f(q["recall"]),f(q["f1"]),f(q["uniform_f1"])]


def contacts(d):
    head = ["Set","Hits","Calls","True pairs","Expected hits","Precision","Recall","F1","Expected F1"]
    lines = [
        "## Long-range contacts",
        "A contact requires index separation of at least 12 and a distance strictly below 8.0 Å. "
        "Each grouped truth set is the union over all conformations for that input. "
        "The entry analysis uses each conformation separately. One call set is counted for each group and seed in the grouped analysis. "
        "All counts pool the three seeds. A dash denotes an undefined ratio.",
        "The control samples the observed number of pairs uniformly without replacement within each input. "
        "For Q calls and H true pairs among P possible pairs the expected hit count is QH/P. "
        "Expected F1 uses the sum of those expectations and the fixed pooled denominator. "
        "The tail probability for each seed follows from the convolution of the input hypergeometric laws. "
        "The three probabilities are separate because seeds share the same inputs.",
    ]
    for t in CHAINS:
        lines.append("### "+label(t))
        for suffix,unit in (("_grouped","Grouped inputs"),("","Individual entries")):
            lines += ["#### "+unit,table(head,(contact_row(label(m),d["contacts"][t+suffix][m]) for m in METHODS))]
        methods = d["uncertainty"][t]["methods"]
        lines += [
            "#### Upper-tail probabilities for grouped hits",
            table(["Method","Seed 0","Seed 1","Seed 2"],(
                [label(m)]+[f(x,6) for x in methods[m]["grouped_tail"]] for m in METHODS)),
            "#### Five-stage contact record",
            "Stages 1 to 3 trace support and recruitment. Stage 2 counts eligible pairs after site decoding "
            "and the removal of central duplex rungs and welded pairs. For short words each candidate must also "
            "have a represented pair slot. Stage 4 intersects the imposed pairs with the "
            "final distance calls. Stage 5 includes all calls, including those outside the patches. "
            "The four following rows measure support and overlap. The rows are not additive.",
        ]
        for group,unit in (("group","Grouped"),("entry","Entry")):
            a = d["funnels"][t][group]
            lines += [table([unit]+head[1:],(contact_row(STAGE_NAMES[k],a[k]) for k in STAGES+EXTRA))]
        lines += ["#### Fixed-state comparisons",
                  "Each comparison uses the same fitted parameters and seed. The four sheet counts are in order from zero to three. "
                  "A change to the flat representation has no effect on a dense quotient."]
        rows,paired = [],[]
        for k in ABLATIONS:
            v = d["ablations"][t][k]
            z = v["grouped"]
            q = v["seeds"].values()
            rows.append([label(k),f(mean(i["rmsd"] for i in q),3),f(mean(i["agreement"] for i in q)),
                       pct(mean(i["reflected"] for i in q)),z["hits"],z["calls"],f(z["f1"]),
                       v["pooled"]["hits"]," / ".join(map(str,v["sheets"]))])
            if k!="full":
                bound = d["uncertainty"][t]["contrasts"][k]
                paired.append([label(k)]+[bounds(bound[m]) for m in ("rmsd","agreement","hits","f1")])
        lines += [table(["Variant","RMSD (Å)","Agreement","Reflections","Group hits","Group calls",
                         "Group F1","Entry hits","Sheet counts"],rows),
                  table(["Full minus variant","RMSD (Å)","Agreement","Group hits","Group F1"],paired)]
    return lines


def supplementary_ribbon(d):
    study=d["folds"]["boundaries1"]["words"]
    rows=[]
    for n,z in sorted(study.items()):
        count=z["words"]
        rows.append([f"{int(n):,}",count,f'{z["first"]}/{18*count}',f'{z["last"]}/{15*count}',
                     f'{z["selected"]}/{count}',f'{z["all_sheets"]}/{4*count}',f(z["maximum"],3),
                     pct(z["max_clash"]),f'{z["passing"]}/{count}',f(z["median_ms"],2),f(z["peak"]/1.e9,3)])
    return [
        "### Additional boundary words",
        "This development calculation used word seeds 0 through 23 at each order. The model seed was "
        "the word seed modulo three. Each order used one warmup, followed by one complete forward "
        "calculation per word. The timing column is the median across words. The memory column is the "
        "largest active peak. Neither statistic replaces the three-repeat measurement on the registered word.",
        table(["Sites","Words","Long rungs","Short rungs","Selected hits","All sheet hits","Max selected Å",
               "Max clashes","Clash passes","Median ms","Peak GB"],rows),
        "The two rung columns count the expected primary partners on the 18- and 15-site strands. "
        "A hit requires a distance below 8 Å between the first and last site. "
        "A clash pass requires fewer than 0.001 nonconsecutive pairs per site within 3.6 Å on the selected sheet. "
        "An independent spatial tree bracketed the reported clash counts on every sheet with radii "
        "3.59999 Å and 3.60001 Å. The tree ran after the forward clock.",
    ]


def speed(d):
    lines = [
        "## Graph scaling",
        "Each order uses a fresh process. One warmup precedes three timed observations per phase. "
        "The table gives median times and peak active device allocations. Each step includes the loss, "
        "reverse pass, clipping, both moments and the exponential moving average. The largest order uses an evaluation only.",
    ]
    rows = []
    for n in ORDERS:
        k = d["grid"][THETA][str(n)]
        rows.append([f"{n:,}",k["slots"],f(k["prep_ms"],3),f(k["ms"],3),f(k.get("step_ms"),3),
                     f(k["peak_bytes"]/1.e9,4),f(k["step_peak_bytes"]/1.e9,4) if "step_peak_bytes" in k else "—"])
    lines += [
        table(["Order","Slots","Prepare (ms)","Forward (ms)","Step (ms)","Forward (GB)","Step (GB)"],rows),
        "The fitted exponent is the least-squares slope of log time or log bytes against log order. "
        f'The lower order is {d["criteria"]["slope_min"]:,}. At least three measurements are required. '
        'Each fit uses available points only. The largest graph has 68,719,476,736 ordered positions. '
        'Its pair operator is implicit. There is no measured training step at that order.',
    ]
    rows = []
    for m in LINEAGE:
        series = d["grid"][m]
        point = series.get("32768",{})
        fit = d["slopes"][m]
        def scalar(k,unit=1):
            v = point.get(k)
            return "—" if v is None else f(v/unit,3)
        rows.append([label(m),scalar("prep_ms"),scalar("ms"),scalar("step_ms"),
                     scalar("step_peak_bytes",1.e9)]+[f(fit.get(k,{}).get("slope"),4)
                            for k in ("ms","step_ms","step_peak_bytes")])
    lines += [
        "### Historical measurements at 32,768 and fitted exponents",
        table(["Method","Prepare (ms)","Forward (ms)","Step (ms)","Step (GB)","Forward α","Step α","Step memory α"],rows),
        "The historical curves stop at the last available measurement. The timing comparisons are conditional on "
        "the recorded hardware and software. A fitted exponent is an empirical statistic. "
        "The complexity proof and the storage assumptions appear in `MATHEMATICS_THETA_V2.md`.",
        "## Four-sheet ribbon scaling",
        "One deterministic four-symbol word is used at each order. Times include partitioning, ribbon construction, "
        "the mode field, preparation, the trunk and all four geometric sheets. "
        "The planted first ladder has 18 rungs. The boundary distance joins the first and last symbols at the coaxial seam. "
        "A clash is a nonconsecutive pair below 3.6 Å. The reported rate divides the count by the number of sites.",
    ]
    rows = []
    for n in RIBBONS:
        q = d["ribbons"][str(n)]
        t = q["topology"]
        rows.append([f"{n:,}",t["genus"],t["span"],t["duplex"],f(q["prep_ms"],2),f(q["ms"],2),
                     f(q["peak_bytes"]/1.e9,3),q["sheet"],f(q["distances"][q["sheet"]],3),
                     q["clashes"][q["sheet"]],f(q["clash_fraction"]*100,5)+"%"])
    both = [d["ribbons"][str(n)] for n in (30000,32768)]
    lines += [
        table(["Order","Genus","Span","Rungs","Prepare (ms)","Total (ms)","Peak (GB)","Sheet",
               "Seam (Å)","Clashes","Rate"],rows),
        table(["Order","Sheet 0 (Å)","Sheet 1 (Å)","Sheet 2 (Å)","Sheet 3 (Å)","Clashes by sheet"],(
              [f"{n:,}"]+[f(x,4) for x in q["distances"]]+[" / ".join(map(str,q["clashes"]))]
              for n,q in zip((30000,32768),both))),
        f'The selected boundary contact was recovered on {sum(int(q["contact"]) for q in both)} of the two largest words. '
        'The repeated timings reuse each word. The table gives no population recovery rate for unplanted sequences.',
    ]
    return lines


def evidence(d):
    x = d["restore"]
    e = d["execution"]
    checks = d["protected"]["counts"]
    return [
        "## Integrity and replay",
        f'The source inventory includes {d["lock"]["count"]:,} entries. The SHA-256 digest of `{LOCK}` is '
        f'`{d["lock"]["sha256"]}`. The protected inventory contained {sum(checks[:6]):,} historical entries, '
        f'{checks[6]} first-edition source entries and {checks[7]} first-edition release entries. '
        'The final comparison required equality with the initial digest inventory.',
        f'The verifier rejected {len(d["negative"]):,} controlled corruptions. The restore check covered '
        f'{x["checkpoints"]} execution records and {x["predictions"]:,} predictions. The recorded byte difference was '
        f'{x["changed"]}. Network events were {e["blocked"]}. The external charge was USD {e["charge_usd"]:.2f}.',
        table(["Historical directory","Release SHA-256"],([k,"`"+h+"`"] for k,h in sorted(d["source_sha256"].items()))),
        f'The numerical source is `{FILE}`. The independent verification record is `results/verification.json`. '
        'The release inventory is `RELEASE.sha256`. Run the following command in the release directory.',
        "```sh\n"+VERIFY+"\n```",
    ]


def failures(d,classes=("Primary",)):
    return [v for v in d["verdicts"].values() if v["section"] in classes and v["verdict"]=="FAIL"]


def limits(d):
    missing = failures(d,("Primary","Qualification","Integrity"))
    goals = failures(d,("Design",))
    lines = ["## Scope of the result"]
    if missing:
        lines.append("The following required checks failed. The complete specification is therefore unproved.")
        lines.append(table(["Quantity","Observed","Required"],(
            [x["text"],exact(x["value"]),x["operator"]+" "+exact(x["limit"])] for x in missing)))
    else:
        lines.append("All required inequalities held on the registered observations.")
    if goals:
        lines.append("The following design objectives were outside their target intervals. "+
                     ", ".join(x["text"] for x in goals)+".")
    lines += [
        "The 10.5 GB limit covers development as well as the timed schedule. Four development processes exceeded "
        "that limit and stopped. The highest sample was 10,714,600,512 bytes. The two memory checks use separate records.",
        "The pre-run boundary protected target coordinates. A manual inspection of the Scratch assignment file exposed "
        "several held-out identifiers and symbol strings before enrollment. Those strings had no role in the fit or in "
        "selection of numerical controls. The metadata check used no coordinates. This rules out a claim of complete input blindness.",
        "A finite bit comparison is evidence for its listed states and shapes. It does not bound all possible floating-point inputs. "
        "The planted matrix and corridor examples test specified families. An arbitrary unobserved matrix, a dense set of contacts "
        "or a spatial cell with unbounded occupancy requires a different bound.",
        "The grouped intervals depend on the observed distinct sequences. A true contact recovered in several conformations can "
        "change several entry counts. Such counts must not be interpreted as independent evidence.",
    ]
    return lines


def results(d):
    return "\n\n".join([
        "# Θ-Net v2 · Measured results",AUTHOR,"Version 2.0.0 · Apple M4 Pro · FP32",
        "## Main measurements",*summary(d),section_counts(d),*limits(d),*protocol(d),
        *qualification(d),*accuracy(d),*contacts(d),*speed(d),*supplementary_ribbon(d),*checks(d),*evidence(d),
        "## Figures",
        "1. [Graph scaling and device memory](figures/fig1_v2_scaling_262k_light.pdf)\n"
        "2. [Ribbon scaling, products and contact dipoles](figures/fig2_large_ribbon_multigrid_light.pdf)\n"
        "3. [Accuracy and contact survival](figures/fig3_twelve_model_accuracy_light.pdf)\n"
        "4. [Parity, repeatability and reconstruction](figures/fig4_parity_determinism_light.pdf)",
    ])+"\n"


def next_test(d):
    keys = [k for k,v in d["verdicts"].items() if v["verdict"]=="FAIL" and v["section"]=="Primary"]
    if any(k.startswith(("R1","Scratch")) for k in keys):
        return ("In a separate study, resample complete training groups and keep the fold assignments fixed. "
                "Measure the conditional change in proper rotation error and the transition from patch recruitment to "
                "selected contacts for each number of rigid stems. Validate the sign rule and the patch closure on a new split.")
    if any(k.startswith("A_") for k in keys):
        return ("In a separate training study, compare identical initial weights with at least three decay transition times. "
                "Measure the paired agreement and RMSD at 12 s intervals on the validation partition.")
    if any(k.startswith("R2_") for k in keys):
        return ("In a separate training study, compare the fitted edge lengths with order-specific torsion constraints. "
                "Use the same validation molecules to measure both bond MAE and proper RMSD.")
    if any(k.startswith("D_") for k in keys):
        return ("In a separate study, compare the stress decrease with the spectral lower bound for each validation example. "
                "Vary the relaxation coefficient under the original time limit.")
    if any(k.startswith(("graph","training","forward","alpha","L_")) for k in keys):
        return ("In a separate run, measure the memory and execution time of each transition between the two levels. "
                "Compare 2,048 and 4,096 rows at the same clock and cache limit.")
    return ("Test more than one independent planted word per order in a separate study. "
            "Vary repeat density and cell occupancy. Check the genus, support recall, proper alignment and peak bytes independently.")


def handoff(d):
    return "\n\n".join([
        "# Θ-Net v2 · Handoff",AUTHOR,
        "## Goal",
        "Test exact reversible state recovery, row-streamed differentiation, two-level matrix products and four-sheet "
        "contact geometry under a fixed local memory ceiling. Compare the fitted model with the available frozen measurements.",
        "## Assumptions",
        "The inputs, sample counts, grouping convention and software versions are fixed. The rank certificate applies to "
        "the specified factors. The linear storage and work bounds use fixed channel counts, bounded support and bounded cell occupancy. "
        "The two-state sign decision uses only observable data and registered training controls.",
        "## Result",*summary(d),section_counts(d),*limits(d),
        "## Failed attempt",
        "In the first qualification rehearsal, repeated-index accumulation in the Metal endpoint gradient changed repeat signatures. "
        "One gather per leaf and a fixed reduction removed that source of variation. "
        "The early development trials and their failures are described in `research.md`.",
        "## Evidence",
        f'The lock file is `{LOCK}`. The digest is `{d["lock"]["sha256"]}`. '
        f'The tests are in `results/phase/`. The per-run records are in `results/locked/`. The checked tables are in `{FILE}`. '
        'The mathematical claims and their limits are in `MATHEMATICS_THETA_V2.md`.',
        "## Replay command","```sh\n"+VERIFY+"\n```",
        "## Next test",next_test(d),
    ])+"\n"


def research(d):
    lines = [Path("protocol/notebook.md").read_text().rstrip(),
             "## Final enrollment and observations",
             f'The development inventory has {len(d["folds"])} records. The pre-run inventory was '
             f'`{d["lock"]["sha256"]}`. It includes the mathematical specification, code, tests, '
             'native libraries, development records, qualification results and protocol.',
             *summary(d),section_counts(d),*limits(d),*evidence(d),
             "## Development index",
             "The following records are in `results/development/`. Each record contains its source digest, "
             "run time stamp, host, partition and measured data. An exploratory trial is evidence for that state only. "
             "The final test estimates use only the enrolled implementation.",
             table(["Record","SHA-256"],(["`"+k+".json`","`"+r["sha256"]+"`"] for k,r in sorted(d["folds"].items()))),
             "## Next test",next_test(d)]
    return "\n\n".join(lines)+"\n"
