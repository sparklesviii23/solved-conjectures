# (c) 2026 Vlad-Andrei Pomirleanu
"""Use unrounded sample statistics for every inequality and rank."""

from statistics import mean, stdev
from register import THETA, LINEAGE, PUBLIC, METHODS, ORDERS
from evidence import require

LABELS = {k: k for k in LINEAGE} | {
    "Omega-Net": "Ω-Net",
    "Omega2-Net": "Ω²-Net",
    "Xi-Net": "Ξ-Net",
    "Sigma-Net": "Σ-Net",
    "Theta-Net": "Θ-Net v1",
    THETA: "Θ-Net v2",
    "Scratch": "R1-Scratch",
}
VARIANTS = dict(
    full="Full",
    no_weld="No coaxial holonomy",
    matrix="27 × 27 contact matrix",
    no_flank="No flanking relief",
    flat="Flat P = 8",
    sheet_zero="Sheet zero",
)
ENGINES = dict(metal="M4 Pro Metal", mlx="MLX CPU", cpu="PyTorch CPU")


def series(group, model, key):
    return [v[key] for v in group[model].values()]


def estimates(group, metric, reverse=False):
    rows = {}
    for model in group:
        values = series(group, model, metric)
        rows[model] = dict(
            n=len(values), mean=mean(values), sd=stdev(values) if len(values) > 1 else None
        )
    for row in rows.values():
        row["rank"] = 1 + sum(
            (x["mean"] > row["mean"] if reverse else x["mean"] < row["mean"]) for x in rows.values()
        )
    return rows


def rankings(groups):
    ranks = {}
    for task, metrics in {
        "A": ("rmsd", "agreement", "overlap"),
        "D": ("dist", "sq"),
        **{t: ("rmsd", "mae", "agreement", "bond", "reflected", "overlap") for t in PUBLIC},
    }.items():
        group = groups["M4_" + task]
        ranks[task] = {m: estimates(group, m, m == "agreement") for m in metrics}
    return ranks


def parity_rows(phase):
    rows = []
    from compare import CASES

    for mode in ("initial", "fitted"):
        for case in CASES:
            cell = [q for q in phase["parity"][mode].values() if q["case"] == case]
            require(len(cell) == 3)
            rows.append(
                dict(
                    mode=mode,
                    case=case,
                    output=max(a["max_output"] for a in cell),
                    gradient=max(a["max_gradient"] for a in cell),
                )
            )
    return rows


def decisions(d):
    import math,operator
    ops = {"<":operator.lt,">":operator.gt,"≤":operator.le,"≥":operator.ge,"=":operator.eq}
    rows = {}
    def add(key,text,number,op,limit,section="Primary"):
        require(key not in rows and math.isfinite(number) and math.isfinite(limit),"Decision input")
        rows[key] = dict(text=text,value=number,operator=op,limit=limit,section=section,
                         verdict="PASS" if ops[op](number,limit) else "FAIL")
    def metric(task,name):
        return d["rankings"][task][name][THETA]["mean"]
    def improvement(task,name,reference):
        return max(d["contacts"][task][m][name] for m in reference if d["contacts"][task][m][name] is not None)
    phase = d["phase"]
    summaries = list(phase["local"].values())
    proof = [z["v2"] for z in summaries]
    cfg = d["criteria"]
    g = cfg["gates"]
    table = phase["summary"]
    def check(*args):
        add(*args,section="Qualification")
    check("size_low","Parameters and numeric controls",cfg["total"],"≥",740000)
    check("size_high","Parameters and numeric controls",cfg["total"],"≤",765000)
    check("tests","Successful cases",table["tests"],"≥",780)
    check("each","Smallest backend test count",min(sum(t["tests"].values()) for t in summaries),"≥",260)
    check("directions","Directional comparisons",table["directional"],"≥",168)
    check("repeat","Repeated evaluations",table["repeats"],"≥",3)
    check("updates","Joint fit updates",table["updates"],"≥",160)
    check("identical","Unequal repeat signatures",table["mismatches"],"=",0)
    check("outputs","Maximum relative output error",table["max_output"],"<",g["phase_relative"])
    check("gradients","Maximum relative gradient error",table["max_gradient"],"<",g["phase_relative"])
    check("subnormal","Minimum subnormal pattern count",min(t["subnormals"]["count"] for t in summaries),"=",g["patterns"])
    check("sub_bits","Subnormal errors",sum(t["subnormals"]["bit_errors"] for t in summaries),"=",0)
    check("scramble","Target replacements per backend",min(t["scramble_cases"] for t in summaries),"≥",18)
    check("scramble_bits","Changed observation bits",sum(t["changed_bits"] for t in summaries),"=",0)
    check("words","Changed shear words",sum(v["word_errors"] for v in proof),"=",0)
    check("tiled_bits","Changed row output bits",sum(v["stream_bits"] for v in proof),"=",0)
    check("tiled_grad","Maximum row gradient error",max(v["stream_gradient"] for v in proof),"<",1.e-6)
    check("shear_grad","Maximum shear derivative error",max(v["reverse_gradient"] for v in proof),"<",1.e-6)
    check("rank","Minimum certified global and local rank",min(v["rank"]["minimum"] for v in proof),">",2000)
    check("rank_exact","Triangle rank from dyadic determinants",
          min(v["rank"]["product"]["exact_lower"] for v in proof),">",2000)
    check("rank_spectral","Triangle count from restricted singular values",
          min(v["rank"]["product"]["numerical_lower"] for v in proof),">",2000)
    actual=[q for v in proof for q in (v["rank"]["graph"],*v["rank"]["additional"])]
    check("rank_initial","Graph A anchor rank from exact determinants",
          min(q["anchor"]["exact_lower"] for q in actual),">",2000)
    check("rank_initial_inside","Graph A restricted interior count",
          min(q["interior"]["lower"] for q in actual),">",2000)
    hierarchy=[h for v in proof for h in v["hierarchy"]+v["matched"]]
    check("product","Minimum Frobenius error ratio",min(t["ratio"] for t in hierarchy),"≥",2.5)
    check("product_exact","Smallest integer lower bound for stored factors",
          min(t["enclosure"]["intervals"]["factor"]["lower_milli"] for t in hierarchy)/1000.,"≥",2.5)
    check("product_computed","Smallest integer lower bound for computed products",
          min(t["enclosure"]["intervals"]["computed"]["lower_milli"] for t in hierarchy)/1000.,"≥",2.5)
    check("orthogonal","Maximum scale correlation",max(max(t["scaled_inner_products"]) for t in hierarchy),"<",1.e-5)
    check("phase_bytes","Changed qualification array bytes",phase["reconstruction"]["changed_bytes"],"=",0)
    check("corridor","Slowest median corridor time in ms",max(v["corridor"]["median"] for v in proof),"<",25.)
    check("span","Minimum recovered ladder span",min(v["corridor"]["span"] for v in proof),">",9900)
    check("witness","Largest shared-patch distance in Å",max(max(v["patch"]["distances"]) for v in summaries),"<",7.5)
    add("A_rmsd","A RMSD",metric("A","rmsd"),"<",g["rmsd"])
    add("A_pre","A RMSD against pre-Θ minimum",metric("A","rmsd"),"<",
        min(d["rankings"]["A"]["rmsd"][k]["mean"] for k in LINEAGE[:-2]))
    add("A_rank","A RMSD rank",d["rankings"]["A"]["rmsd"][THETA]["rank"],"=",1)
    add("A_agreement","A agreement",metric("A","agreement"),"≥",g["agreement"])
    add("A_time","A mean full step in ms",mean(series(d["groups"]["M4_A"],THETA,"step_mean_ms")),"<",19.)
    add("D_dist","D distance error",metric("D","dist"),"≤",g["distance"])
    add("D_floor","D violations of rank bound",sum(series(d["groups"]["M4_D"],THETA,"below_floor")),"=",0)
    for t in ("R1","Scratch"):
        name = LABELS.get(t,t)
        for kind,suffix in (("grouped","_grouped"),("entry","")):
            key = t+suffix
            x = d["contacts"][key][THETA]
            section = "Primary" if t=="R1" or suffix else "Diagnostics"
            add(key+"_hits",name+" "+kind+" hits",x["hits"],">",0,section)
            add(key+"_uniform",name+" "+kind+" hits over expectation",x["hits"],">",x["uniform_hits"],section)
            if t=="Scratch" and suffix:
                add(key+"_f1",name+" grouped F1 over expectation",x["f1"],">",x["uniform_f1"])
                for m in ("hits","f1"):
                    add(key+"_"+m+"_prior",name+" grouped "+m.upper()+" over pre-Θ maximum",
                        x[m],">",improvement(key,m,METHODS[:-2]))
        funnel = d["funnels"][t]["group"]
        add(t+"_dipole",name+" grouped hits on imposed dipoles",funnel["reached"]["hits"],">",0)
        add(t+"_weld",name+" grouped hits on coaxial welds",funnel["via_weld"]["hits"],">",0)
    add("R1_rmsd","R1 proper RMSD in Å",metric("R1","rmsd"),"≤",g["R1_rmsd"])
    add("R1_agree","R1 agreement",metric("R1","agreement"),"≥",g["R1_agreement"])
    add("R1_mirror","R1 reflection fraction",metric("R1","reflected"),"≤",g["R1_mirror"])
    add("Scratch_mirror","R1-Scratch reflection fraction",metric("Scratch","reflected"),"<",g["Scratch_mirror"])
    add("R2_rmsd","R2 proper RMSD in Å",metric("R2","rmsd"),"≤",g["R2_rmsd"])
    add("R2_bond","R2 bond MAE in Å",metric("R2","bond"),"≤",g["R2_bond"])
    chart = d["grid"][THETA]
    point = chart["32768"]
    for k,item,description in (("prep","prep_ms","preparation in ms"),("forward","ms","forward in ms"),
                      ("step","step_ms","Adam and EMA in ms"),("step_memory","step_peak_bytes","step in bytes")):
        metric_name = "step_bytes" if k=="step_memory" else k+"_ms"
        goal_name = "step_goal_bytes" if k=="step_memory" else k+"_goal"
        add("graph_"+k,"Graph 32,768 "+description,point[item],"<",g[metric_name])
        add("goal_"+k,"Graph 32,768 "+description,point[item],"<",g[goal_name],"Design")
    add("training","Graph 131,072 step in bytes",chart["131072"]["step_peak_bytes"],"<",g["extreme_bytes"])
    add("forward","Graph 262,144 inference in bytes",chart["262144"]["peak_bytes"],"<",g["extreme_bytes"])
    add("alpha","Forward time exponent",d["slopes"][THETA]["ms"]["slope"],"≤",g["alpha"])
    add("alpha_step","Step time exponent",d["slopes"][THETA]["step_ms"]["slope"],"≤",g["alpha"])
    for n in (30000,32768):
        q = d["ribbons"][str(n)]
        label = f"L {n:,} "
        slug = f"L_{n}_"
        add(slug+"time",label+"end-to-end time in ms",q["ms"],"<",g["chain_ms"])
        add(slug+"peak",label+"peak in bytes",q["peak_bytes"],"<",g["chain_bytes"])
        add(slug+"planar",label+"genus",q["topology"]["genus"],"=",0)
        add(slug+"span",label+"outer span",q["topology"]["span"],">",n-80)
        add(slug+"ladder",label+"planted ladder matches",q["topology"]["duplex"],"=",18)
        add(slug+"contact",label+"selected boundary distance in Å",q["distances"][q["sheet"]],"<",8.)
        add(slug+"clash",label+"clash fraction",q["clash_fraction"],"<",.001)
        add(slug+"worst",label+"largest boundary distance on any sheet in Å",max(q["distances"]),"<",8.,"Diagnostics")
    add("A_goal","A RMSD",metric("A","rmsd"),"<",g["rmsd_design"],"Design")
    add("A_goal2","A lower RMSD target",metric("A","rmsd"),"<",4.26,"Design")
    add("R2_goal","R2 proper RMSD in Å",metric("R2","rmsd"),"≤",g["R2_rmsd_goal"],"Design")
    add("R2_bond_goal","R2 bond MAE in Å",metric("R2","bond"),"≤",g["R2_bond_goal"],"Design")
    def final(*args):
        add(*args,section="Integrity")
    final("history","Historical inventory entries",sum(d["protected"]["counts"][:6]),"=",2665)
    final("original","First edition source entries",d["protected"]["counts"][6],"=",316)
    final("release","First edition published entries",d["protected"]["counts"][7],"=",400)
    final("spend","External cost in USD",d["execution"]["charge_usd"],"=",0)
    final("blocked","Network attempts",d["execution"]["blocked"],"=",0)
    final("memory","Largest sampled combined schedule allocation in bytes",d["execution"]["combined_peak"],"≤",cfg["active_bytes"])
    final("development_memory","Largest interrupted development sample in bytes",
          max(v["combined"] for v in d["interruptions"]["aborts"]),"≤",cfg["active_bytes"])
    final("negative","Rejected corruptions",len(d["negative"]),"≥",g["negative_min"])
    final("replay","Changed prediction bytes",d["restore"]["changed"],"=",0)
    return rows


def finish(d):
    from development import limits
    d["interruptions"]=limits()
    d.update(rankings=rankings(d["groups"]),parity_rows=parity_rows(d["phase"]))
    d["verdicts"] = decisions(d)
    d["counts"] = {name:{k:sum(z["verdict"]==k and z["section"]==name for z in d["verdicts"].values())
                         for k in ("PASS","FAIL")}
                   for name in ("Qualification","Primary","Design","Diagnostics","Integrity")}
    return d
