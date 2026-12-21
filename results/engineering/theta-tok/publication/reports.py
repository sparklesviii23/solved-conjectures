#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Prepare the tables directly from the receipts, with separate exploratory sections."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()

from statistics import mean,median
from common import OUT,ROOT,AUTHOR,read,digest
from schedule import SEEDS,DOMAINS,SHORT,KEYS,CASES,SPEC
from evidence import audit
from verify_published import REJECT

LABELS=dict(zip(SHORT,("Byte BPE","Unigram","Fixed K = 8","Entropy patch","Θ-Tok","VQ-FSQ")))
SPATIAL=dict(zip(KEYS,("Raw Θ-Net","EGNN","FSQ + Θ-Net","Θ-Tok × Θ-Net")))
DOMAIN=dict(zip(DOMAINS,("Text","Reference","Speech","Assembly","Scan")))
NAMES={k:("R1-Scratch" if k=="Scratch" else "Scan" if k=="dragon" else k)for k in CASES}
OPS=("+","-","*","%")
DOC=[]
def add(line=""):
    DOC.append(line.strip()+"\n")

def table(headers,rows,left=1):
    values=[list(map(str,r))for r in rows]
    if not values or any(len(row)!=len(headers) for row in values):
        raise ValueError(("Table extent",headers))
    lines=[headers,["---" if j<left else "---:" for j in range(len(headers))]]+values
    add("\n".join("| "+" | ".join(row)+" |" for row in lines))

def f(x,n=3):
    return f"{x:,.{n}f}".replace("-","−")
def signed(x,n=3):
    return (f"{x:+.{n}f}".replace("-","−") if abs(x)>=.5*10**(-n) else f(0,n))
def pm(stat,n=3,scale=1.):
    return f(scale*stat["mean"],n)+" ± "+f(scale*stat["sd"],n)
def perrow(s,k,n=2):
    return f(s[k]["mean"],n)
def report(path):
    return read(OUT/(path+".json"))

def t1(s,q,refine):
    add("## T1 · Exact coding and shift retention")
    add("The natural units are bytes for text and reference, signed samples for speech and triples for the two spatial domains. A compact descriptor is a computational row. The Rice tape retains all bits and carries its own span lengths. Below, byte ratio is original size divided by tape size. A value below one indicates expansion.")
    a=s["t1"]
    items=[(DOMAIN[d],a[d]["theta"])for d in DOMAINS]
    table(["Source","Sites","Input B","Coarse rows","Sites/row","Tape B","Byte ratio","Bit errors"],
          [(d,f(v["sites"],0),f(v["bytes"],0),perrow(v,"tokens",0),perrow(v,"rows_per_token",3),
            perrow(v,"packed_bytes",0),perrow(v,"byte_ratio",3),f(v["changed_bits"]["max"],0)) for d,v in items])
    add("For the two byte streams, the optional rANS implementation uses a separate entropy model on the same modular transform. The rate includes its serialized probabilities. The natural byte-rate comparison below uses the mean of three executions.")
    table(["Stream","Rice bits/B","rANS B","rANS bits/B","Encode MB/s","Decode MB/s","Bit errors"],
        [(DOMAIN[d],f(8*a[d]["theta"]["packed_bytes"]["mean"]/a[d]["theta"]["bytes"]),
          f(v["bytes"]["mean"],0),f(v["bpb"]["mean"]),f(v["encode_rate"]["mean"]/1.e6,2),
          f(v["decode_rate"]["mean"]/1.e6,2),0)for d in ("text","reference") for v in [a[d]["theta"]["ans"]]])
    add("### Natural extents by method")
    add("Encode and decode rates are millions of physical sites per second. The comparison tokenizers operate on serialized bytes, so their counts can exceed the number of multibyte sites. Size excludes shared dictionaries and weights. Bit errors give the mean Hamming distance in bits per full stream. Retention is the mean percentage of complete interior intervals preserved over seven prefixes and three seeds.")
    rows=[]
    for d in DOMAINS:
        for tag in SHORT:
            v=a[d][tag]
            rows.append([DOMAIN[d],LABELS[tag],perrow(v,"tokens",0),perrow(v,"packed_bytes",0),
                perrow(v,"changed_bits",0),f(100*v["shift"]["mean"],4),f(v["encode_sites_s"]["mean"]/1.e6,2),
                f(v["decode_sites_s"]["mean"]/1.e6,2)])
    table(["Source","Method","Rows","Bytes","Bit errors","Retained %","Encode","Decode"],rows,2)
    add("### Prefix and rotation diagnostics")
    add("Matched endpoints after offsets of 1, 2, 3, 5, 7, 13 and 31 sites are counted beyond the physical exclusion band. Every one of the 105 Θ-Tok comparisons retained every eligible original interval. Byte BPE and Unigram also retained nearly all intervals in these data. The fixed grid recovered some shifts in the multibyte cases.")
    table(["Method"]+[f"+{k}"for k in SPEC["T1"]["shifts"]],
        [[LABELS[k]]+[f(100*mean(a[d][k]["by_shift"][j] for d in DOMAINS),4)for j in range(7)] for k in SHORT])
    add("The preceding percentages weight each domain equally. The generated inputs below test a stronger assertion, namely equality of every interior cut. The constant ring is an exact counterexample even when the horizon is enlarged.")
    cases=q["shifts"]["examples"]
    table(["Generated input","Tests","Cut disagreements","Minimum retained %","Mean retained %"],
        [[name,len(rows),sum(r["boundary_symdiff"]>0 for r in rows),
          f(100*min(r["fraction"]for r in rows),3),f(100*mean(r["fraction"]for r in rows),3)]
         for name,rows in cases.items()])
    v=q["rotations"]["requantized"]
    add(f"The cyclic constant-word witness retained 0 of {q['shifts']['witness']['base']} intervals under a one-site cyclic shift. The two held-out geometric domains underwent 240 rigid motions in total, with zero changed intrinsic cuts. In the separate negative control, rounding rotated Cartesian coordinates first retained just {v['matches']} of {v['base']} intervals ({f(100*v['fraction'],3)}%).")
    table(["Source","Motions","Minimum retained %","Cut differences","Max product error"],
        [[DOMAIN[d],v["count"],f(100*v["min"],2),v["drift"],f"{v['roundoff']:.3g}"] for d in ("coordinates","scan")for v in [a[d]["theta"]["rotations"]]])
    extended=report("supplement/shifts")["stats"]
    add("### Secondary test at every offset from one to 37")
    add("Each direction has 111 comparisons per source. Repeated cyclic shifts are identical across the three seeds. Their repetition checks consistency. The seven original prefixes per domain and seed were also matched against the primary records. The additional byte test compares the 64-byte descriptor of every complete aligned span. Typed sources instead verify equality of the aligned physical input and use the same local integer maps within each matched span.")
    rows=[]
    for d in DOMAINS:
        for kind in ("prefix","cyclic"):
            v=extended[d][kind]
            rows.append([DOMAIN[d],kind,v["comparisons"],v["changed"],f(100*v["minimum"],5),f(v["matches"],0),
                         "—"if v["changed_germs"]is None else str(v["changed_germs"])])
    table(["Source","Shift","Trials","With cut drift","Min kept %","Aligned spans","Changed germs"],rows,2)
    add("These are empirical checks on five finite streams. The generated counterexample precludes a distribution-free guarantee. [Every offset and result](results/supplement/shifts.json) is available.")
    add("### Common byte scaling")
    add("All streams here are periodic extensions of a held-out byte array. A table cell is median encode / median decode in million raw bytes per second. Each median uses the three registered seeds. The common raw unit is one byte, including for serialized waveforms and coordinates.")
    scale=s["scaling"]
    table(["Source at 100M"]+[LABELS[t]for t in SHORT],
      [[DOMAIN[d]]+[f(v["encode"]["median"]/1.e6,1)+" / "+f(v["decode"]["median"]/1.e6,1)
         for k in SHORT for v in [scale[d][k][-1]]] for d in DOMAINS])
    table(["Θ-Tok, raw bytes"]+[DOMAIN[d]for d in DOMAINS],
       [[f(n,0)]+[f(v["encode"]["median"]/1.e6,1)+" / "+f(v["decode"]["median"]/1.e6,1)
                 for d in DOMAINS for v in [scale[d]["theta"][j]]]for j,n in enumerate(SPEC["T1"]["sizes"])])
    add("The fixed baseline copies blocks. The scalar and entropy paths lose information. The two subword methods use fixed two-byte identifiers. The primary Θ-Tok path allocates a single frame, while all comparison methods work in 65,536-byte blocks. Clocked operations exclude preparation, allocation and the external equality check. The complete grid of 540 size measurements is in [the scaling records](results/scaling).")
    add("### Secondary check with equal block capacity")
    add("This follow-up restarts the Θ-Tok frame at 65,536 bytes on exactly the original offsets. Per-direction rates are native medians at 100 million bytes. Loop seconds include block allocation and verification. Peak MB includes domain acquisition. It can therefore be much larger than a single block.")
    table(["Stream","Encode MB/s","Decode MB/s","Loop seconds","Tape MB","Peak MB"],
        [[DOMAIN[d],f(v["encode_bytes_s"]/1.e6,2),f(v["decode_bytes_s"]/1.e6,2),
          f(v["loop_s"]),f(v["tape_bytes"]/1.e6,3),f(v["peak"]/1.e6,1)] for d in DOMAINS for v in [refine["blocked"][d]]])

def t2(s):
    d=s["t2"]
    tags=SHORT[:5]
    text=("code","prose","reference")
    add("## T2 · Equal-time causal prediction")
    add("Each architecture has 995,968 parameters. The 15 fits used identical initial arrays and held-out windows within seed. Values are mean bits per original byte ± sample standard deviation over three seeds. The three seeds also select different test windows, so the deviations combine content and training variation.")
    table(["Method","Code","Scientific prose","Reference","Mean steps","Selected step","Seconds"],
       [[LABELS[k]]+[pm(d[k]["text"][t]["bpb"]) for t in text]+[perrow(d[k],"steps",0),
          perrow(d[k],"selected",0),perrow(d[k],"seed_s",3)] for k in tags])
    wins=[min(tags,key=lambda k:d[k]["text"][t]["bpb"]["mean"])for t in text]
    assert len(set(wins))==1
    gap=[d["theta"]["text"][t]["bpb"]["mean"]-d["bpe"]["text"][t]["bpb"]["mean"]for t in text]
    add("The lowest mean score in all three domains came from "+LABELS[wins[0]]+". The corresponding Θ-Tok minus BPE gaps were "+", ".join(signed(x)for x in gap)+" bits/byte. These comparisons concern the fixed causal feature interface. They provide no advantage for Θ-Tok on these three predictive scores.")
    add("### Arithmetic with 12-digit operands")
    add("Cells give complete exact answers out of 768 and, in parentheses, the mean percentage of correctly placed digits. Generation includes the newline. A correct digit is insufficient for an exact answer. The control computes integers directly and has no next-byte digit score.")
    rows=[]
    for k in tags:
        row=[LABELS[k]]
        for op in OPS:
            x=d[k]["arithmetic"][op]
            row.append(f"{x['exact']} ({f(100*x['digit']['mean'],2)}%)")
        rows.append(row)
    rows.append(["CRT control"]+[str(d["theta"]["control"][op]) for op in OPS])
    table(["Method","Addition","Subtraction","Multiplication","Sum mod 97"],rows)
    add("The exact arithmetic control reconstructs bounded sums and differences. All test products exceed one residue tuple's range. Two six-digit limbs per operand, modular partial products and explicit carry propagation recover the full product. Decoding the complete result from fitted byte logits is a separate problem. No learned method produced a complete correct sum, difference or product.")
    add("### Prefix perturbations")
    add("The original test bytes are scored under all prefixes of length one through seven. Here accuracy is top-one percentage, ΔPPL is relative perplexity change in percent and loss is unshifted minus shifted accuracy in percentage points. Shift means give each of the 21 seed–shift pairs equal weight. Positive changes in the last two columns indicate deterioration.")
    rows=[]
    for k in tags:
        for t in text:
            v=d[k]["text"][t]
            rows.append([LABELS[k],t,f(100*v["accuracy"]["mean"],3),signed(v["shift_ppl_pct"]["mean"],4),
                 signed(v["shift_ppl_pct"]["max"],4),signed(v["shift_acc_pp"]["mean"],4)])
    table(["Method","Domain","Accuracy %","Mean ΔPPL %","Max ΔPPL %","Mean loss, pp"],rows,2)
    add("The following table averages all 45 model, domain and seed combinations separately within each offset. The final column measures exact-answer accuracy loss in percentage points, averaged over operations, models and seeds. A near-zero change can result from an already low starting score.")
    raw=[report(f"t2/{k}_{seed}")["evaluation"]for k in tags for seed in SEEDS]
    shifts=[]
    for j in range(1,8):
        rows=[r["text"][t] for r in raw for t in text]
        pnl=mean(100*(v[j]["perplexity"]/v[0]["perplexity"]-1)for v in rows)
        acc=mean(100*(v[0]["accuracy"]-v[j]["accuracy"])for v in rows)
        exact=mean(100*(r["arithmetic"][0][op]["accuracy"]-r["arithmetic"][j][op]["accuracy"])
                   for r in raw for op in OPS)
        shifts.append(["+"+str(j),signed(pnl,4),signed(acc,4),signed(exact,4)])
    table(["Prefix bytes","Mean ΔPPL %","Byte loss, pp","Exact loss, pp"],shifts)
    table(["Mean exact loss, pp","Addition","Subtraction","Multiplication","Sum mod 97"],
          [[LABELS[k]]+[signed(100*d[k]["arithmetic"][op]["shift_drop"]["mean"],4)for op in OPS]for k in tags])
    add("### Fixed-state sensitivity")
    add("Changes are masked minus original bits per byte, with weights held fixed. Masked identifiers use index zero. These effects include changes in the input distribution. They cannot establish the benefit a refitted system would obtain.")
    table(["Masked group","Code","Prose","Reference","Exact / 3,072"],
        [[name]+[signed(v[t]["mean"]-d["theta"]["text"][t]["bpb"]["mean"],5) for t in text]+[str(v["exact"])]
          for key,name in (("residues","Two decimal summary slots"),("pieces","Piece identifiers"),("local","Local bytes and combinations"))
          for v in [d["theta"]["ablations"][key]]])
    checks=[row for r in raw for row in r["causality"].values()]
    add(f"All {sum(a['probes']for a in checks)} fitted suffix perturbations gave {sum(a['changed_bits']for a in checks)} changed prefix logit bits. [Per-seed checkpoints and score traces](results/t2) include answer digests, shifted scores and model-selection curves.")

def t3(s,refine):
    a=s["t3"]
    a2=refine["audio"]
    add("## T3 · Streaming waveform reconstruction")
    add(f"The held-out duration is {a['rows'][0]['samples']/16000:.4f} s at 16 kHz. All four compact paths transmit {f(a['rows'][1]['bits']['mean'],0)} bits including final padding. A code is unused if its test occurrence count is zero. Mel bands have no comparable single joint label. Lossless reconstruction has zero error. Real time is elapsed signal duration divided by the combined encode and decode time.")
    rows=[]
    for v in a["rows"]:
        rows.append([v["method"],perrow(v,"bits_sample",5),"Exact" if v["snr_db"]is None else pm(v["snr_db"],2),
            pm(v["lsd_db"],2),"—"if v["dead_percent"]is None else pm(v["dead_percent"],3),
            f(v["rtf"]["mean"],1)+"×",perrow(v,"changed_bits",0)])
    table(["Method","Bits/sample","SNR, dB","LSD, dB","Unused %","Real time","Changed bits"],rows)
    add(f"Peak test memory reached {a['max_test']/1.e6:.2f} MB. The largest fitting job used {a['max_fit']/1.e6:.2f} MB. A time-domain SNR ranking and a spectral ranking give different answers. The Mel decoder reconstructs phase iteratively. Its band magnitudes are informative for the spectral metric even when sample phase is wrong.")
    add("### Secondary check on rare waveform labels")
    add("One unused label motivated a separate fit. Low-occupancy training cells were reassigned by splitting well-populated, high-distortion cells. The table still has 256 centroids. The lift, sample width, bit rate, train/validation partitions and test speakers stay fixed. The validation-selected tables were fixed before this second scoring pass. This reuses the original test set, so the new result is exploratory.")
    rows=[]
    for seed in SEEDS:
        base=report(f"t3/test_{seed}")["rows"][1]
        new=refine["rows"][f"test-{seed}"]["row"]
        rows.append([str(seed),sum(i==0 for i in base["usage"]),new["unused"],new["unused_complete"],min(new["complete_usage"]),
              f(base["snr_db"]),f(new["snr_db"]),f(new["lsd_db"]),f(new["real_time"],0)+"×"])
    table(["Seed","Unused before","After","Full frames only","Min count","SNR before","After","LSD after","Real time"],rows)
    add(f"On the same {a2['rate']:.5f} bits/sample, mean SNR was {a2['snr_db']:.3f} dB and mean log-spectral distance was {a2['lsd_db']:.3f} dB. Peak memory in the new fit and decode checks was {a2['fit_peak']/1.e6:.1f} and {a2['test_peak']/1.e6:.1f} MB. [Secondary fit traces and usage histograms](results/supplement/refinements/results.json) retain complete and padded-frame counts.")

def t4(s,paired,disjoint):
    add("## T4 · Paired geometric reconstruction")
    g=s["t4"]
    add("The assembly and mesh cases use the v4 pipeline. R1 and R1-Scratch use the exact v3 observation and coefficient partitions for all Θ-Net variants. EGNN on the four-symbol tasks uses a v4 R1 transfer and a different front end. Three-seed means are shown. Parent and compact clocks include the initial geometric solve and final correction.")
    add("### Accuracy at the original resolution")
    add("RMSD uses proper alignment. Edge MAE uses archived local restraints, adjacent pairs for R1, and local edges for the scan. Both distances are in Å except on the scan, which retains its native units. Reflection preference is the percentage of unrestricted fits with a negative determinant. Contacts require distance below 8 Å and different chains in the assemblies or a gap of at least 12 sites in the four-symbol tasks.")
    rows=[]
    for case in CASES:
        for tag in KEYS:
            v=g[case][tag]
            c=v.get("contact")
            rows.append([NAMES[case],SPATIAL[tag],pm(v["rmsd"],4),perrow(v,"edge_mae",5),
                f(100*v["reflected"]["mean"],2)]+[f(100*c[k]["mean"],3)if c else "—"for k in ("precision","recall","f1")])
    table(["Case","Path","RMSD","Edge MAE","Reflect %","Prec. %","Recall %","F1 %"],rows,2)
    add("The raw four-symbol replay matched all 102 R1 and 69 R1-Scratch reference predictions from the earlier runs, counting each seed and coordinate record. Nine distinct R1 words share 34 references and 21 distinct R1-Scratch words share 23. Long-range contacts are sparse. All paths missed every one of the 14 R1 reference pairs. On R1-Scratch the lifted path recovered a mean 28 of 449 reference pairs while making 4,783 calls. Its F1 was only 1.070%.")
    add("### Time and storage")
    add("The site count is the original order, summed over distinct words for the four-symbol tasks. Core and total times are milliseconds. Speed is the mean within-seed raw time divided by method time. Higher is faster. Graph MB is the counted active graph representation. Peak MB is the maximum measured process-tree plus device and cache bound across seeds.")
    rows=[]
    for case in CASES:
        for tag in KEYS:
            v=g[case][tag]
            rows.append([NAMES[case],SPATIAL[tag],f(v["order"],0),perrow(v,"groups",0),
                f(v["core_s"]["mean"]*1000,2),f(v["seconds"]["mean"]*1000,2),
                f(v["rate"]["mean"],0),perrow(v,"speedup",3)+"×",
                f(v["active_graph_bytes"]["mean"]*1.e-6,3),f(v["memory"]["max"]*1.e-6,1)])
    table(["Case","Path","Sites","Groups","Core ms","Total ms","Sites/s","Speed","Graph MB","Peak MB"],rows,2)
    add("Each factor below is paired with the original Θ-Net estimate at the same seed. A ratio below one is a regression. The graph count excludes transient parts of the fine solver and must be read alongside whole-process peaks.")
    table(["Lifted case","Sites/group","Core speed","Full speed","Graph reduction","Peak reduction"],
       [[NAMES[c]]+[pm(g[c]["theta"][k],3)for k in ("factor","core_speedup","speedup","graph_reduction","memory_reduction")]for c in CASES])
    add("The raw and lifted scan cores differ by almost a factor of five. The measured restriction and assembly cost more than the saved core time. For the small R1 cases, padding and mapping can make the active representation larger. None of the five enrolled lifted paths had a mean full speed ratio above one.")
    rows=[]
    for case in ("7K00","4V88","dragon"):
        for tag in ("raw","theta"):
            rows0=[report(f"t4/{case}_{tag}_{seed}")["timings"]for seed in SEEDS]
            rows.append([NAMES[case],SPATIAL[tag]]+[f(1000*mean(v[k]for v in rows0),2)for k in
                ("geometry_s","assembly_s","core_s","post_s")]+[f(rows0[0]["port_count"],0),str(max(v.get("deficient",0)for v in rows0)) if tag=="theta"else "—"])
    table(["Case","Path","Geometry ms","Assembly ms","Trunk ms","Correction ms","Directed ports","Rank loss"],rows,2)
    cy=report("t4/dragon_theta_13")["timings"]["cycles"]
    add(f"The scan grouped 1,048,576 sites into 119,395 patches. Of {cy['triangles']:,} original triangles, {cy['collapsed']:,} collapsed and {cy['retained']:,} remained nondegenerate under projection. The chain check found {cy['nonzero']} nonzero boundaries of projected face boundaries. This checks incidence consistency. It gives no guarantee of identical topology.")
    add("### Secondary common-word comparison")
    add("The primary v3 test words do not recur in the training split of their own task. Two R1-Scratch test words also occur in the v4 transfer model's R1 training split and six more occur in R1 validation. Removing the union from every method leaves 13 distinct R1-Scratch inputs, 15 references and 59 true long-range contacts. R1 keeps all nine inputs. No prediction was regenerated for this check.")
    c=disjoint["cases"]["Scratch"]["methods"]
    table(["R1-Scratch, common inputs","RMSD","Word RMSD","Edge MAE","Reflect %","Recall %","F1 %"],
        [[SPATIAL[k]]+[f(v[n],5)for n in ("rmsd","word_rmsd","edge_mae")]+
          [f(100*v[n],3)for n in ("reflected","recall","f1")]for k in KEYS for v in [c[k]["mean"]]])
    add("RMSD weights coordinate records equally. Word RMSD first averages the records of each observed word. The raw and lifted record-weighted means differ by less than 0.005 Å. The small, paired subset does not support a general accuracy advantage. [Exact set membership and results](results/supplement/disjoint.json) are retained.")
    add("### Secondary timing with stable row binning")
    add("This implementation replaces the two coarse-edge sorts with stable row binning and one short sort of distinct neighbors per row. It also fuses channel means and short-circuits the ordered frame search. Across the three cases, each of three seeds is repeated three times in a rotated order with all three paths. The table gives medians of nine times per path, then the median and range of nine paired raw-to-binned time ratios. Cases above one ran faster with the new implementation.")
    rows=[]
    for c in ("7K00","4V88","dragon"):
        v=paired["cases"][c]
        r=v["ratio"]["raw"]
        rows.append([NAMES[c]]+[f(1.e3*v["absolute"][tag]["seconds"],1)for tag in ("raw","enrolled","binned")]+
            [f(r["median"],3)+"×",f(r["min"],3)+"–"+f(r["max"],3),str(r["faster"])+"/9",
            str(v["agreement"]["coordinate_equal"])+"/27"])
    table(["Case","Raw ms","Lifted ms","Binned ms","Speed","Range","Faster","Equal outputs"],rows)
    table(["Case","Binned sites/s","Binned peak MB","Lifted / binned","Max constant gap"],
        [[NAMES[c],f(v["absolute"]["binned"]["sites_s"],0),f(v["absolute"]["binned"]["peak_bytes"]*1.e-6,1),
          f(v["ratio"]["enrolled"]["median"],3)+"×",f"{v['max_intercept_gap']:.2e}"] for c,v in paired["cases"].items()])
    n=sum(v["coordinate_equal"] for v in paired["rows"])
    inputs=[v for v in paired["rows"]if v["method"]=="binned"]
    add(f"Of 81 fresh coordinate arrays, {n} matched their enrolled digests byte for byte. Of the 27 row-binned estimates, {sum(v['tape_equal']for v in inputs)} preserved the internal lattice digest and {sum(v['pivots_equal']for v in inputs)} preserved the pivot digest. The constant gap is the largest absolute difference in the additive quadratic term divided by the larger of one and its original magnitude. That term is recorded outside the predictor. These are exploratory implementation measurements on known cases. [All 81 timings](results/supplement/paired/results.json) remain distinct from T4.")

def training(s,dense):
    step=s["step"]
    add("## Full causal update over 100 million raw bytes")
    add("This is an end-to-end systems measurement of the 137,216-parameter predictor. Each run has one starting state and one parameter update. The training period is 786,432 bytes. The cut count varies with the seed. Per-span labels are a coarse byte, a length and six folded innovation bytes. The eight 256-way factors predict summaries, while the independent tape retains exact invertibility.")
    rows=[]
    for seed in SEEDS:
        z=report(f"step/{seed}")
        rows.append([seed,f(z["count"],0),f(z["leaves"],0),f(z["target_count"],0),f(z["mean_nats"],6),
           f(z["gradient_norm"],6),f(z["update_norm"],6),f(z["total_s"]),f(report(f"resources/step-{seed}")["combined"]/1.e6,2)])
    table(["Seed","Spans","Leaves","Labels","Nats/label","Gradient norm","Update norm","Total s","Peak MB"],rows)
    add(f"The primary mean time was {pm(step['total_s'])} s, or {perrow(step,'rate',0)} raw bytes/s. The largest combined peak was {step['memory']['max']/1.e9:.6f} GB. The native head scratch is 524,288 bytes for 512 rows by 256 FP32 scores. No full-stream logit or per-layer activation array is kept.")
    table(["Seed","Cuts s","Pyramid s","Forward s","Reverse s","Adam ms","Reversed merges","Pyramid MB"],
        [[z["seed"]]+[f(z[k],4)for k in ("boundary_s","pyramid_s","forward_s","backward_s")]+
          [f(z["adam_s"]*1000),f(z["reversed_merges"],0),f(z["pyramid_bytes"]*1.e-6,2)]for z in [report(f"step/{seed}")for seed in SEEDS]])
    add("The prefix tree stores four signed 64-byte anchors per leaf and parallel aggregate words. A down-sweep subtracts each contribution and verifies every original leaf. Per-block hidden and loss arrays are recomputed. The reverse sweep covers all labels before the first Adam update. Exact backward refers to that analytical derivative with fixed integer features. The floating arithmetic has finite precision.")
    add("### Secondary dense Metal training")
    add("The primary run uses Metal routing followed by Accelerate matrix products on dense, padded blocks. In the following separate implementation all trainable matrix products use Metal 8 by 8 SIMD-group operations with four high/low products per pair. Eight heads execute together. A threadgroup holds the 8 by 256 score tile in 8,192 bytes. Global memory holds only the current slab's errors during reverse accumulation. Fixed feature construction, summation across slabs and Adam are on the host.")
    qual=report("supplement/dense/qualification")["qualification"]
    add(f"The generated comparison against an independent binary64 calculation covered {len(qual['tests'])} lengths plus initial and 160-update fitted states. Worst gradient error was {qual['maximum']['gradient_ppm']:.4f} ppm. Worst parameter-vector error was {qual['maximum']['state_ppm']:.4f} ppm. Long runs below compare against a complete, separate Accelerate evaluation of the same stream and starting weights.")
    values=dense["runs"]
    rows=[]
    for r in values:
        v=r["data"]
        z=v["stats"]
        diff=v["parity"]
        rows.append([v["seed"],f(z["slabs"],0),int(z["padded_rows"]),f(z["forward_s"]),f(z["backward_s"]),f(v["total_s"]),
            f(r["resources"]["combined"]/1.e6,2),f(diff["gradient_ppm"],4),f(diff["state_ppm"],4),f"{diff['mean_nats_abs']:.2e}"])
    table(["Seed","Slabs","Pad","Forward s","Reverse s","Total s","Peak MB","Grad ppm","State ppm","Loss gap"],rows)
    equal=sum(r["data"]["parity"]["state_cpu_equal"] and r["data"]["parity"]["gradient_cpu_equal"] for r in values)
    high=max(r["resources"]["combined"] for r in values)
    g=max(r["data"]["parity"]["gradient_ppm"]for r in values)
    v=max(r["data"]["parity"]["state_ppm"]for r in values)
    loss=max(r["data"]["parity"]["mean_nats_abs"]for r in values)
    add(f"All three cut digests and label counts matched. In {equal}/3 reference reruns, both the CPU state and gradient digests reproduced the original values exactly. The three Metal steps averaged {mean(r['data']['total_s'] for r in values):.3f} s. The largest combined bound, including the later reference rerun, was {high/1.e9:.6f} GB. The reference clock is excluded from Metal step time. The measured errors use full-vector norms, including all biases. [Dense step receipts](results/supplement/dense/results.json) give the complete record.")
    table(["Secondary criterion","Observation","Result"],
       [[title,obs,"Pass"if passed else "Miss"]for title,obs,passed in [
        ("Gradient error below 10 ppm",f(g,4)+" ppm",g<10),
        ("Updated state error below 10 ppm",f(v,4)+" ppm",v<10),
        ("Loss gap below 0.00001 nats",f"{loss:.3e} nats",loss<1.e-5),
        ("Combined memory below 2.50 GB",f(high/1.e9,4)+" GB",high<2.5e9),
        ("Combined memory at most 2.20 GB",f(high/1.e9,4)+" GB",high<=2.2e9)]])
    add("Full update timings and prediction quality should be read separately. With a fresh random initialization, a uniform factor would give about 5.545 nats per label. These single steps are a gradient and resource test. The next-byte language experiment above estimates learned prediction quality.")

def qualification(q):
    add("## Qualification and determinism")
    dist=q["discrete"]
    gradient=q["gradient"]
    add(f"The pre-run suite recorded {q['tests']:,} checks. It exercised {q['roundtrip']['cases']:,} modular round trips covering {q['roundtrip']['primary_words']:,} input values, including malformed byte sequences, arbitrary words, subnormal and exceptional floating-point bit patterns, prime lengths, short tails, samples and triples. The total bit error was zero.")
    table(["Adversarial family","Round trips"], [[k,f(n,0)] for k,n in q["roundtrip"]["groups"].items()])
    add(f"Metal, MLX and PyTorch were each compared on 2,048 generated streams. All {dist['cuts']:,} coarse intervals gave identical cuts. The Metal gather matched native germ bytes and zero-filled tail entries. Integer device contractions matched all {dist['contraction_entries']:,} reference entries. The fitted surrogate comparison included Accelerate. Reported discrepancies below are parts per million in relative norm.")
    pairs=q["parity"]["pairs"]
    rows=[]
    for label,v in pairs["initial"].items():
        z=pairs["step160"][label]
        rows.append([label]+[f(row[k],6)for row in (v,z)for k in ("forward_ppm","cotangent_ppm","weight_ppm")])
    table(["Backends","Forward 0","Input 0","Weight 0","Forward 160","Input 160","Weight 160"],rows)
    add(f"The independent {gradient['positions']}-position dense-head check against binary64 differentiation had an absolute loss difference of {gradient['loss_abs']:.3e} nats. The analytical gradient differed by {gradient['grad_ppm']:.6f} ppm and the updated parameter vector by {gradient['adam_ppm']:.6f} ppm. This measurement is independent of the two-shear surrogate shown in the table.")
    v=q["causal"]
    add(f"The causal probes scrambled {v['cases']:,} suffixes, checked {v['checked_words']:,} state words and compared {v['stream_pairs']} paired training traces. All prefix bits were unchanged. Each of five tokenizer interfaces passed 12 additional prefix tests. All {len(q['corruption'])} corruption labels were unique. The negative tests reject damaged inputs and inconsistent framing. The [qualification file](results/phase1/qualification.json) records every label, example and value.")
    h=q["host"]
    add(f"The portable host check reproduced {h['raw']:,} input bytes, {h['tokens']:,} spans and {h['cases']} numerical cases. It reported zero changed bits, zero changed cuts and maximum error {h['max_ppm']:.6f} ppm. It identifies itself as SM {h['sm']}. No SM75 device result was observed. Local cross-backend agreement does not certify external execution.")

def custody(s):
    add("## Custody and resources")
    before=report("custody/before")
    after=report("custody/after")
    assert before==after and s["custody"]["all_trees"]
    assert s["custody"]["protected_change"]==0
    add("The initial preflight stopped before evaluation when six extra desktop metadata files were found relative to the historical planar tree. They totaled 36,888 bytes. All were retained and individually inventoried. The effective premeasurement and postmeasurement checks cover the historical digests and complete current trees separately. The two recorded custody files are byte-identical. All ten directories had equal complete inventories across these measurements.")
    rows=[]
    for name in sorted(before["complete"]):
        v=before["complete"][name]
        rows.append([name,f(v["files"],0),f(v["bytes"],0),v["links"],v["sha256"][:16],0])
    v=before["v4_full"]
    rows.append(["theta-net-v4",f(v["files"],0),f(v["bytes"],0),v["links"],v["sha256"][:16],0])
    table(["Directory","Files","Bytes","Links","Live digest prefix","Changed B"],rows)
    add("Θ-Net v4 had a locked code and data inventory without a public release roster at enrollment. Its 56 measurement entries, 103 data entries and whole-tree snapshot were verified separately. All 12 local data-manifest entries matched. The comparison used read-only predecessor data and coefficients. See [the complete custody records](results/custody) and [the preflight history](protocol/enrollment_history.json).")
    r=s["resources"]
    add(f"The 193 primary worker receipts cover {r['elapsed_s']/60:.2f} minutes of elapsed worker time. The largest combined measurement was {r['max_bytes']/1.e9:.6f} GB. The largest workspace observation during primary measurement was {r['max_workspace']/1.e6:.2f} MB and the minimum observed free space was {r['min_free']/2**30:.3f} GiB. Publication assembly and follow-ups occurred after that workspace sample. The local run used no cloud resources, for a cloud cost of $0.00.")
    add("The numerical workers inherited a network-denying profile and the Python socket audit hook. The acquisition receipts total 99,333,592 bytes in Phase 0. No subsequent network access was required. The sampled accounting and the distinction between the local, public and external verification paths are detailed in [handoff.md](handoff.md).")
    add("## Evidence index")
    add("[Source freeze](results/theta_tok_code_lock/sha256_before_runs.txt) · [Raw receipts](results/resources) · [Aggregate data](results/summary.json) · [Mathematics](MATHEMATICS_THETA_TOK.md) · [Experimental methods](research.md) · [Reproduction](handoff.md)")
    table(["Plate","Light vector","Light raster","Dark raster"],
       [[title,f"[PDF](output/pdf/plate_{i}_light.pdf)",f"[PNG](output/pdf/plate_{i}_light.png)",f"[PNG](output/pdf/plate_{i}_dark.png)"]
       for i,title in enumerate(["Scaling and memory","Lifting, shifts and arithmetic","Speech and spatial graphs","Causality and ablations"],1)])

def opening(s,q,refine,paired,dense):
    add(AUTHOR)
    add("# Θ-Tok | Results and limitations")
    add("## Gate ledger")
    add("**Five criteria were refuted, missed or left unmeasured.** The original full geometric runs also failed to show an end-to-end speedup. The learned predictor did not acquire exact long arithmetic. The comparisons below retain these outcomes even where a later implementation performed better.")
    assert set(s["misses"])=={"universal_shift","crt_linear_order","single_word_products","audio_usage","external_sm75"}
    table(["Claim","Outcome","Evidence"],[
       ["Universal interior identity","Refuted","143 of 370 generated shifts changed cuts. A constant ring admits no equivariant nontrivial bounded-gap partition."],
       ["Linear comparison of residue words","Refuted","Translation in a finite cyclic group cannot preserve a strict total ordering."],
       ["Arbitrary 24-digit products in one tuple","Out of range","The modulus is 115,425,778,890,936,064. The exact control uses multiple limbs."],
       ["No unused compact speech label","Miss","Seed 13 used 255 of 256 labels. Seeds 29 and 53 used all 256."],
       ["External SM75 parity","Unmeasured","Host verification passed. No external GPU was tested."]],3)
    add("Two further findings matter for interpreting the benchmarks.")
    add("- **Sequence prediction.** Byte BPE had the lowest mean bits per byte on code, prose and the four-symbol reference. None of the five fitted models produced an exact sum, difference or product on the 12-digit tests. Θ-Tok and BPE each produced 9 correct modular answers out of 768.\n- **Spatial inference.** The enrolled lifted path was slower end to end on every case, despite a 4.86× scan trunk speed ratio and 76% reduction in active scan storage. The transfer comparator shares two R1-Scratch inputs with its training set and six with its validation set. A common-input sensitivity calculation is reported separately.")
    peak=s["step"]["memory"]["max"]
    slow=s["gates"]["throughput_100"]["value"]
    add(f"**Verified primary results.** The exact codec restored every measured bit. All 105 held-out prefix comparisons retained all complete interior spans. Three continuous 100-million-byte steps ran in {s['step']['total_s']['mean']:.2f} s on average and peaked at {peak/1.e6:.2f} MB. The slowest full-size median across the five byte streams and both codec directions was {slow/1.e6:.2f} million bytes/s.")
    a=refine["audio"]
    g=max(r["data"]["parity"]["gradient_ppm"]for r in dense["runs"])
    ratio=[paired["cases"][c]["ratio"]["raw"]["median"]for c in ("7K00","4V88","dragon")]
    add(f"**Exploratory results.** With the same compact rate, the revised training procedure used all 256 labels in all three speech tests and averaged {a['snr_db']:.2f} dB SNR. The separate row-binned implementation reached paired median speed ratios of {ratio[0]:.3f}×, {ratio[1]:.3f}× and {ratio[2]:.3f}× versus raw inference on 7K00, 4V88 and the scan. A separate dense Metal run measured up to {g:.4f} ppm gradient difference from the matched CPU execution. These comparisons were designed after viewing primary results.")
    add("### Numerical thresholds met by the enrolled runs")
    table(["Criterion","Threshold","Observation"],
        [["Lossless round trips","Zero changed bits","10,512 generated trials and all five held-out streams exact"],
         ["Mean sites per coarse row","4 through 20","7.460 through 16.303 across domains"],
         ["Held-out interval agreement","At least 98%","100% on every registered pair"],
         ["Rigid motion","Zero intrinsic cut drift","0 changes on 240 held-out motions"],
         ["Surrogate parity","Below 10 ppm",f"{q['parity']['peak_ppm']:.6f} ppm worst across local backends"],
         ["Discrete identity and causality","Zero changes","0 different boundaries and 0 altered prefix bits"],
         ["100M byte throughput","Above 50 and 100 million/s",f"{slow/1.e6:.2f} million/s minimum median"],
         ["100M combined memory","At most 2.20 GB and below 2.50 GB",f"{peak/1.e9:.6f} GB peak"],
         ["Waveform streaming","Below 200 MB",f"{s['t3']['max_test']/1.e6:.2f} MB peak"],
         ["Historical and live custody","Zero changed bytes","All ten current tree inventories matched"]],3)
    add("Tables use arithmetic means over seeds 13, 29 and 53 unless a median, maximum or pooled count is specified. The symbol ± denotes sample standard deviation over three runs. GB and MB are decimal. Primary results and secondary studies have separate source rosters. [The experimental design](research.md) specifies partitions, timing boundaries and comparators.")

def main():
    s=report("summary")
    assert audit()==s
    q=report("phase1/qualification")
    refine=report("supplement/refinements/results")
    disjoint=report("supplement/disjoint")
    paired=report("supplement/paired/results")
    dense=report("supplement/dense/results")
    opening(s,q,refine,paired,dense)
    t1(s,q,refine)
    t2(s)
    t3(s,refine)
    t4(s,paired,disjoint)
    training(s,dense)
    qualification(q)
    custody(s)
    target=ROOT/"RESULTS_THETA_TOK.md"
    content="\n".join(DOC)
    if REJECT.search(content):
        raise ValueError("Editorial invariant")
    if (ROOT/"RELEASE.sha256").exists() or "--check" in sys.argv:
        assert target.read_text()==content
    else:
        target.write_text(content)
    print("Numerical report",digest(target))

if __name__=="__main__":
    main()
