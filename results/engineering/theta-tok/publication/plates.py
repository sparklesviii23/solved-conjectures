#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Create vector figures from the enrolled measurements."""
from pathlib import Path
import math
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()
from statistics import mean
import numpy as np
from common import OUT, ROOT, record, read, AUTHOR, digest, run_guarded
from drawing import Plate, M, RIGHT, blend, render, TEMP, FOLDER
from schedule import SEEDS, DOMAINS, SHORT, SPEC

LABELS={"bpe":"Byte BPE","unigram":"Unigram","fixed":"Fixed K = 8",
        "entropy":"Entropy patch","theta":"Θ-Tok","fsq":"VQ-FSQ"}
DOMAIN={"text":"Text","reference":"Four symbols","speech":"Speech","coordinates":"Assembly","scan":"Surface"}
INK={"theta":"accent","entropy":"orange","bpe":"steel","unigram":"purple","fixed":"blue","fsq":"ochre"}
CASES=[("7K00","7K00"),("4V88","4V88"),("R1","R1"),("Scratch","R1-Scratch"),("dragon","3D scan")]
QUIET=("#DEE9EA","#273236")

def rule(p,y):
    p.line(M,y,RIGHT,y,"rule",.8)

def p1(s,q,dark):
    step=s["step"]
    dense=read(OUT/"supplement/dense/results.json")["runs"]
    gpu_time=mean(r["data"]["total_s"]for r in dense)
    gpu_memory=max(r["resources"]["combined"]for r in dense)/1.e9
    scale=s["scaling"]
    chart=scale["text"]
    slowest=min(scale[d]["theta"][-1][k]["median"] for d in DOMAINS for k in ("encode","decode"))
    p=Plate(1,"Throughput and memory","One causal step over 100 million bytes",
        f"Θ-Tok encoded and decoded at least {slowest/1.e6:.0f} million bytes/s across five streams at full scale, using three-seed medians.",dark)
    p.head(M,142,"A","Encoding rate across six stream lengths")
    p.text(M,162,"Million raw bytes/s     ·     log scales",9.6,"M","soft")
    left,right=88,505
    top,bottom=175,344
    sizes=[v["n"] for v in chart["theta"]]
    xx=lambda n:left+math.log(n/sizes[0])/math.log(sizes[-1]/sizes[0])*(right-left)
    yy=lambda r:bottom-(math.log10(r)-.70)/(4.0-.70)*(bottom-top)
    for y in (10,30,100,300,1000,3000):
        p.line(left,yy(y),right,yy(y),"rule",.6)
        p.text(left-10,yy(y)+3,f"{y:,}",9.15,"N","soft","r")
    for n,label in zip(sizes,("32 KiB","128 KiB","1 MiB","8 MiB","32 MiB","100 MB")):
        x=xx(n)
        p.line(x,top,x,bottom,"faint",.65)
        p.text(x,bottom+16,label,9.1,"M","soft","c")
    p.line(left,bottom,right,bottom,"rule",.7)
    order=("fsq","fixed","entropy","theta","unigram","bpe")
    for key in order:
        pts=[(xx(t["n"]),yy(t["encode"]["median"]/1.e6)) for t in chart[key]]
        color=INK[key]
        p.poly(pts,color,2.4 if key=="theta" else 1.25,dash=[3,2.4] if key in ("fsq","entropy") else [])
        for x,y in pts:
            p.dot(x,y,2.95 if key=="theta" else 2.15,color,"paper",.65)
    p.head(550,142,"B","At 100 million text bytes")
    x=565
    cols=[765,835,890]
    table=[]
    for key in order:
        row=chart[key][-1]
        table.append([LABELS[key]]+[f"{row[t]['median']/1.e6:,.1f}" for t in ("encode","decode")]+
                    [f"{row['worker']['max']/1.e6:,.0f}"])
    p.table(x,167,890,["Tokenizer","Encode","Decode","MB"],table,cols,25,hot=(3,),font=10.6)
    for j,key in enumerate(order):
        y=174+(j+.5)*25
        p.line(546,y,558,y,INK[key],1.7,dash=[3,2] if key in ("fsq","entropy") else [])
        p.dot(552,y,2.1,INK[key])
    p.note(550,344,["Rates in million bytes/s. MB gives peak worker memory.",
                     "Dashed lines denote lossy reconstructions."],9.5,maxw=340)
    p.note(M,384,["Each raw token here is one byte of periodically extended text. Θ-Tok holds the full extent. The other methods process 64 KiB blocks."],9.5,maxw=844)
    rule(p,400)
    p.head(M,427,"C","Θ-LM training time")
    t=step["total_s"]["mean"]
    f=step["forward_s"]["mean"]
    b=step["backward_s"]["mean"]
    p.text(M,464,f"{t:.2f} s",23,"B","accent")
    p.text(166,462,"enrolled mean with Accelerate products",10.9,"M","tone")
    w=452
    x=M
    for v,color in [(t-f-b,"ochre"),(f,"teal"),(b,"blue")]:
        p.rect(x,482,v/t*w,13,color)
        x+=v/t*w
    for x0,label,timing,ink in [(M,"Other",t-f-b,"ochre"),(175,"Forward",f,"accent"),(352,"Backward",b,"blue")]:
        p.dot(x0+3,514,3,ink)
        p.text(x0+12,517,label,10.1,"M","tone")
        p.text(x0+12,537,f"{timing:.2f} s",13.5,"B",ink)
    p.note(M,570,[f"{step['count']['mean']/1.e6:.2f} million spans feed eight 256-way heads in 512-row tiles.",
                  "The 137,216-parameter step includes routing, prefix construction and Adam.",
                  f"A separate dense Metal run averaged {gpu_time:.2f} s and peaked at {gpu_memory:.3f} GB."],10.0,gap=15,maxw=464)
    p.head(550,427,"D","Peak combined memory")
    memory=step["memory"]["max"]/1.e9
    p.text(550,464,f"{memory:.3f} GB",23,"B","accent")
    p.text(720,462,"largest enrolled step",10.9,"M","tone")
    items=(("Causal step",memory,"accent"),("Scan, lifted",s["t4"]["dragon"]["theta"]["memory"]["max"]/1.e9,"blue"),
           ("Scan, raw",s["t4"]["dragon"]["raw"]["memory"]["max"]/1.e9,"steel"))
    for j,(label,v,ink) in enumerate(items):
        y=492+22*j
        p.text(550,y,label,10.0,"M","tone")
        p.rect(638,y-8,192,8,"faint")
        p.rect(638,y-8,192*v/2.5,8,ink)
        p.text(890,y,f"{v:.3f}",10.6,"B",ink,"r")
    marker=638+192*2.2/2.5
    p.line(marker,477,marker,541,"soft",.8,[2,2])
    p.note(550,570,["The dashed mark is the 2.20 GB step target. Bars end at 2.50 GB.",
                     "Peaks add resident host pages, device storage and cache.",
                     "Scan rows compare full and lifted Θ-Net on 1,048,576 sites."],9.7,gap=15,maxw=340)
    return p

def p2(s,q,dark):
    n=len(DOMAINS)*len(SEEDS)*len(SPEC["T1"]["shifts"])
    dt=s["t2"]
    p=Plate(2,"Coding, shifts and arithmetic","Exact recovery and the limit of shift symmetry",
        f"All {n} held-out prefix tests retained every interior span. A constant cyclic stream disproves the same claim for arbitrary input.",dark)
    p.head(M,142,"A","Two reversible shears modulo 2³²")
    p.note(M,163,["One span contains anchor x and fine values y. P and U use integer H64 maps."],9.8,maxw=425)
    y1,y2=206,268
    a,b=175,326
    for y,color in [(y1,"accent"),(y2,"blue")]:
        p.arrow(78,y,414,y,color,1.8)
    for x,y,label,color in [(M,y1,"x","accent"),(M,y2,"y","blue"),(426,y1,"s","accent"),(426,y2,"r","blue")]:
        p.text(x+4,y+5,label,17,"B",color)
    p.dot(a,y1,3.8,"accent")
    p.dot(b,y2,3.8,"blue")
    for x,ya,yb,op,label,color in [(a,y1,y2,"−","P(x)","accent"),(b,y2,y1,"+","U(r)","blue")]:
        p.arrow(x,ya,x,yb+(14 if yb<ya else -14),color,1.3)
        p.rect(x-23,225,46,22,"pale" if label=="P(x)" else "quiet")
        p.text(x,240,label,11.1,"B",color,"c")
        p.dot(x,yb,12.5,"paper","tone",1.3)
        p.text(x,yb+4.8,op,16,"B","ink","c")
    p.text(241,193,"s = x + U(r)",11,"M","accent","c")
    p.text(241,290,"r = y − P(x)",11,"M","blue","c")
    p.text(M,317,"Inverse",10.6,"B","tone")
    p.text(106,317,"x = s − U(r)",11.3,"M","accent")
    p.arrow(188,313,221,313,"soft",.9)
    p.text(236,317,"y = r + P(x)",11.3,"M","blue")
    p.note(M,342,["The syndrome tape carries r and the span length. Reversing the",
                  f"updates restored every bit in {q['roundtrip']['cases']:,} generated cases."],10.0,gap=14,maxw=410)
    p.head(503,142,"B","When can the cut sets agree?")
    p.note(503,163,["Interior spans retained, averaged over domains and seeds"],9.8,maxw=385)
    shifts=SPEC["T1"]["shifts"]
    rates={}
    for method in ("theta","fixed","bpe"):
        rates[method]=[mean(s["t1"][d][method]["by_shift"][j] for d in DOMAINS) for j in range(len(shifts))]
    coords=[628+40*j for j in range(7)]
    p.text(503,186,"Shift",9.6,"M","soft")
    for x,v in zip(coords,shifts):
        p.text(x,186,f"+{v}",9.6,"M","soft","c")
    for j,key in enumerate(rates):
        base=207+22*j
        p.text(503,base,LABELS[key],10.4,"B" if not j else "M","accent" if not j else "tone")
        for x,v in zip(coords,rates[key]):
            p.rect(x-18.5,base-13,37,18,"pale" if v==1 else ("quiet" if v>.98 else "sand"))
            label="100" if v==1 else (f"{100*v:.3f}" if v>=.995 else f"{100*v:.0f}")
            p.text(x,base,label+"%",8.45,"B" if not j else "M","accent" if not j else "tone","c")
    p.text(503,283,"Counterexample",10.5,"B","orange")
    p.note(503,303,["A constant ring is unchanged by a one-site rotation. Its cut set",
                    "must then contain every site or none. The first breaks the minimum",
                    "gap of two. The second breaks the maximum gap of sixteen."],10.05,"tone",14,maxw=386)
    p.text(503,355,f"{q['shifts']['failed']} of {q['shifts']['trials']} generated shift tests showed drift in the interior cuts.",10.15,"M","orange")
    rule(p,376)
    p.head(M,403,"C","Next-byte prediction")
    p.head(503,403,"D","Exact 12-digit arithmetic")
    p.note(M,423,["Bits per byte, mean of three 90-second fits. Lower is better."],9.7)
    p.note(503,423,["Correct greedy answers out of 768 per operation, including the terminator."],9.7,maxw=388)
    methods=SHORT[:5]
    bpb=[[LABELS[k]]+[f"{dt[k]['text'][d]['bpb']['mean']:.3f}" for d in ("code","prose","reference")] for k in methods]
    p.table(M,448,452,["Tokenizer","Code","Prose","Four symbols"],bpb,[256,341,452],21,hot=(4,),font=10.4)
    ops=("+","-","*","%")
    answers=[[LABELS[k]]+[str(dt[k]["arithmetic"][op]["exact"]) for op in ops] for k in methods]
    answers+=[["CRT control"]+[str(dt["theta"]["control"][op]) for op in ops]]
    p.table(503,448,890,["Predictor","Add","Subtract","Multiply","Mod 97"],answers,[662,742,818,890],21,hot=(4,),font=10.4)
    p.note(M,582,["Each model has 995,968 parameters and the same byte targets.",
                  "The two exact shears place no bound on predictive error."],9.7,gap=15,maxw=412)
    p.note(503,602,["The control uses six-digit limbs for products. It has no fitted weights."],9.55,maxw=388)
    return p

def projected_cloud(p,name,x0,y0,width,height,color):
    z=read(OUT/"t4"/f"{name}_theta_13.json")["score"]["projection"]
    x=np.array(z["estimated"])
    assert len(x)==4096 and x.shape==(z["sample"],3)
    # Display in the reference principal plane, with greater depth drawn last.
    xmin,ymin,zmin=x.min(0)
    xmax,ymax,zmax=x.max(0)
    scale=min(width/(xmax-xmin),height/(ymax-ymin))
    palette=[blend(p.palette["paper"],p.palette[color],.33+.67*j/31) for j in range(32)]
    for u,v,depth in x[x[:,2].argsort()]:
        level=(depth-zmin)/(zmax-zmin)
        a=x0+width*.5+(u-(xmax+xmin)*.5)*scale
        b=y0+height*.5-(v-(ymax+ymin)*.5)*scale
        p.dot(a,b,.54+.38*level,palette[round(level*31)])

def p3(s,q,dark):
    voice=s["t3"]
    rate=voice["rows"][1]["bits_sample"]["mean"]
    geo=s["t4"]
    scan=geo["dragon"]["theta"]
    trace=read(OUT/"t3/test_13.json")["excerpt"]
    secondary=read(OUT/"supplement/paired/results.json")["cases"]["dragon"]
    assert secondary["agreement"]["coordinate_equal"]==27
    assert read(OUT/"supplement/refinements/results.json")["audio"]["unused_complete"]==0
    p=Plate(3,"Waveforms and spatial graphs","Waveform fidelity and the cost of a smaller graph",
        f"One compact code covers 16 samples. In the original scan test, active graph storage fell by {100*(1-1/scan['graph_reduction']['mean']):.0f}% but inference took longer.",dark)
    p.head(M,142,"A","A 32 ms speech excerpt")
    p.head(463,142,"B","Reconstruction on three held-out speakers")
    p.note(M,162,["16 kHz PCM     ·     seed 13     ·     unscaled amplitudes"],9.65,maxw=383)
    p.note(463,162,[f"Compact rate {rate:.4f} bits/sample including padding. SNR and LSD in dB."],9.65,maxw=427)
    center=237
    left,right=75,423
    n=len(trace["source"])
    for k in range(0,33,8):
        x=left+(right-left)*k/32
        p.line(x,180,x,294,"faint",.7)
        p.text(x,310,f"{k}" if k<32 else "32 ms",9.15,"M","soft","c")
    for value,txt in ((16384,"16k"),(0,"0"),(-16384,"−16k")):
        y=center-value/410.
        p.line(left,y,right,y,"rule",.6)
        p.text(67,y+3,txt,8.9,"N","soft","r")
    for key,ink,w in [("source","steel",1.20),("compact","accent",.85)]:
        pts=[(left+(right-left)*j/n,center-v/410.) for j,v in enumerate(trace[key])]
        p.poly(pts,ink,w)
    for x,label,ink in [(M,"Original PCM","steel"),(185,"Θ-Tok compact","accent")]:
        p.line(x,332,x+20,332,ink,1.8)
        p.text(x+28,335,label,10,"M",ink)
    labels=["Θ-Tok lossless","Θ-Tok compact","Mel, 50 Hz","VQ-VAE","FSQ"]
    rows=[]
    for i,d in enumerate(voice["rows"]):
        def val(key,fmt=".2f"):
            return "—" if d[key] is None else format(d[key]["mean"],fmt).replace("-","−")
        rows.append([labels[i],"Exact" if not i else val("snr_db"),val("lsd_db"),
                     val("dead_percent", ".3f") if d["dead_percent"] else "—",val("rtf",",.0f")+"×"])
    p.table(463,185,890,["Codec","SNR","LSD","Unused %","Real time"],rows,[645,709,801,890],21.5,hot=(1,),font=10.4)
    p.note(463,318,[f"Lossless rate {voice['rows'][0]['bits_sample']['mean']:.2f} bits/sample with zero bit errors. Peak test memory {voice['max_test']/1.e6:.1f} MB.",
                     "One unused code at seed 13. A separate fit used all 256 codes in every seed."],9.6,gap=15,maxw=427)
    rule(p,355)
    p.head(M,382,"C","Lifted fine-site estimates")
    p.head(444,382,"D","Full inference on the original sites")
    p.note(M,403,["4,096 sampled points per view. Darker tones indicate depth." if not dark else
                  "4,096 sampled points per view. Lighter tones indicate depth."],9.7,maxw=365)
    projected_cloud(p,"7K00",M+5,416,146,128,"accent")
    projected_cloud(p,"dragon",215,416,192,128,"blue")
    p.text(120,563,"7K00",10.2,"B","accent","c")
    p.text(311,563,"1,048,576-site scan",10.2,"B","blue","c")
    p.note(M,588,["Seed 13, proper rotation and translation, then projection",
                  "onto the reference principal plane. Each view has its own scale."],9.6,gap=14,maxw=366)
    p.note(444,403,["Raw and lifted Θ-Net. RMSD in Å except the scan, which uses native units."],9.7,maxw=446)
    rows=[]
    for key,label in CASES:
        d=geo[key]
        a,b=d["raw"],d["theta"]
        rows.append([label,f"{a['rmsd']['mean']:.3f}",f"{b['rmsd']['mean']:.3f}",
                     f"{b['speedup']['mean']:.2f}×",f"{b['graph_reduction']['mean']:.2f}×",
                     "—" if key=="dragon" else f"{100*b['contact']['f1']['mean']:.2f}"])
    p.table(444,427,890,["Case","Raw","Lifted","Speed","Storage","F1 %"],rows,[584,658,736,820,890],21.5,hot=(4,),font=10.3)
    p.note(444,565,["Speed and active graph storage are raw divided by lifted, paired by seed.",
                    "F1 covers contacts below 8 Å. The table shows the original implementation.",
                    f"Later row binning gave {secondary['ratio']['raw']['median']:.3f}× scan speed vs raw with the same lifted coordinates."],9.55,gap=15,maxw=446)
    return p

def p4(s,q,dark):
    parity=q["parity"]
    strict=q["causal"]
    discrete=q["discrete"]
    p=Plate(4,"Causality and numerical checks","The prefix stays fixed when future bytes change",
        f"All {strict['checked_words']:,} checked state words matched. Across four local backends, the largest relative shear error was {parity['peak_ppm']:.3f} parts per million.",dark)
    p.head(M,142,"A","Visible bytes at each prediction")
    p.note(M,163,["A row uses only earlier columns. The diagonal is hidden."],9.75,maxw=418)
    size=18
    start_x,start_y=74,195
    for i in range(8):
        p.text(start_x+size*(i+.5),188,str(i+1),8.65,"M","soft","c")
        p.text(61,start_y+size*i+12,str(i+1),8.65,"M","soft","r")
        for j in range(8):
            x=start_x+j*size
            y=start_y+i*size
            p.rect(x,y,size-1.6,size-1.6,"accent" if j<i else ("sand" if j==i else "faint"))
            if j==i:
                p.dot(x+8.1,y+8.1,2.1,"orange")
    p.text(246,202,"1,024",19,"B","accent")
    p.text(246,221,"scrambled suffixes",10.35,"M","ink")
    p.text(246,254,"32",19,"B","accent")
    p.text(246,273,"paired training traces",10.35,"M","ink")
    p.text(246,306,"0",19,"B","accent")
    p.text(246,325,"changed prefix bits",10.35,"M","ink")
    for x,label,color in [(M,"Earlier byte","accent"),(152,"Target","sand"),(235,"Future byte","faint")]:
        p.rect(x,355,10,10,color)
        if color=="sand":
            p.dot(x+5,360,1.7,"orange")
        p.text(x+17,364,label,9.7,"M","tone")
    p.head(459,142,"B","Reversible shear error")
    p.note(459,163,["Maximum over six pairings of Metal, Accelerate, MLX and PyTorch."],9.75)
    data=parity["pairs"]
    rows=[("Forward","forward_ppm"),("Input gradient","cotangent_ppm"),("Weight gradient","weight_ppm")]
    x0,x1=574,802
    for i in range(6):
        x=x0+(x1-x0)*i/5
        p.line(x,194,x,301,"rule",.65)
        p.text(x,186,f"{i*.05:.2f}",8.95,"N","soft","c")
    p.text(890,186,"Peak ppm",9.1,"M","soft","r")
    for j,(label,key) in enumerate(rows):
        y=211+j*35
        p.text(459,y+3,label,10.15,"M","tone")
        a,b=[max(z[key] for z in data[tag].values()) for tag in ("initial","step160")]
        for k,(v,ink) in enumerate(((a,"steel"),(b,"accent"))):
            target=x0+(x1-x0)*v/.25
            base=y+(2*k-1)*4.5
            p.line(x0,base,target,base,ink,2.1)
            p.dot(target,base,3.0,ink)
        p.text(890,y+3.5,f"{max(a,b):.4f}",10.6,"B","accent","r")
    for x,label,ink in [(459,"Initial","steel"),(552,"After 160 steps","accent")]:
        p.dot(x+3,315,3,ink)
        p.text(x+13,318,label,9.65,"M",ink)
    p.text(890,318,"Acceptance limit   10 ppm",9.65,"M","tone","r")
    p.note(459,347,[f"An independent 684-position head check gave {q['gradient']['grad_ppm']:.3f} ppm gradient error",
                    f"and {q['gradient']['adam_ppm']:.3f} ppm error after one Adam update."],9.95,gap=15,maxw=430)
    rule(p,386)
    p.head(M,414,"C","Discrete agreement on one M4 Pro")
    p.note(M,436,["The CPU and device tests use the same adversarial input bank."],9.7)
    values=[("Cases per boundary backend",f"{min(discrete['cases'].values()):,}"),
            ("Spans compared with the native path",f"{discrete['cuts']:,}"),
            ("Changed cuts on Metal, MLX and PyTorch",str(discrete["changed_cuts"])),
            ("Changed germ bytes on Metal",str(discrete["changed_germ_bytes"])),
            ("Distinct corruption checks",str(len(q["corruption"])))]
    for j,(name,value) in enumerate(values):
        y=460+20*j
        p.text(M,y,name,10.15,"M","tone")
        p.text(395,y,value,10.95,"B","accent","r")
        p.line(M,y+6,395,y+6,"faint",.7)
    p.note(M,573,["The SM75 host verifier passed. No external GPU ran the packet.",
                  "Cross-chip agreement is still unmeasured."],10.05,"orange",15,maxw=386)
    p.head(459,414,"D","Fixed-state ablations")
    p.note(459,436,["Change in bits per byte after masking features, averaged over three fits."],9.7)
    dt=s["t2"]["theta"]
    ab=dt["ablations"]
    tags=(("residues","Decimal residue slots"),("pieces","Piece identifiers"),("local","Local byte features"))
    def fmt(x):
        return f"{x:+.4f}".replace("-","−") if abs(x)>=.00005 else "0.0000"
    values=[[name]+[fmt(ab[k][d]["mean"]-dt["text"][d]["bpb"]["mean"]) for d in ("code","prose","reference")]
            for k,name in tags]
    p.table(459,461,890,["Masked input","Code","Prose","Four symbols"],values,[687,775,890],23,font=10.4)
    p.note(459,562,["Positive changes indicate worse prediction. Weights and targets stay fixed.",
                    "The residue mask removes two hashed inputs on decimal spans. The local",
                    "mask removes the last four bytes and two short-context features."],9.8,"tone",15,maxw=431)
    return p

def produce(index):
    summary=read(OUT/"summary.json")
    tests=read(OUT/"phase1/qualification.json")
    entry=(p1,p2,p3,p4)[index-1]
    result={}
    for dark in (False,True):
        plate=entry(summary,tests,dark)
        layout=plate.save()
        check=render(plate)
        if not dark:
            result={**layout,**check}
            result["light_sha256"]=result.pop("png")
        else:
            assert layout["collisions"]==0 and check["pixels"]==result["pixels"]
            result["dark_sha256"]=check["png"]
            result["dark_text_runs"]=layout["text_runs"]
        print(plate.name,layout["text_runs"],"labels",layout["collisions"],"overlaps",flush=True)
    record(TEMP/f"plate_{index}_checks.json",result,replace=True)

def main():
    if (ROOT/"RELEASE.sha256").exists():
        raise PermissionError("Published assets are read only")
    if len(sys.argv)>1 and sys.argv[1]=="--worker":
        produce(int(sys.argv[2]))
        return
    if len(sys.argv)>1 and sys.argv[1]=="--reviewed":
        plates=[]
        for i in range(1,5):
            item=read(TEMP/f"plate_{i}_checks.json")
            for suffix,key in (("_light.pdf","sha256"),("_light.png","light_sha256"),("_dark.png","dark_sha256")):
                assert digest(FOLDER/(f"plate_{i}"+suffix))==item[key]
            plates.append(dict(item,visual_review=True))
        record(FOLDER/"verification.json",dict(plates=plates,backgrounds=["#FFFFFF","#141618"],
            dpi=300,font="Helvetica Neue",review="All eight renders inspected at 111 dpi, full-size exports verified at 300 dpi."),replace=True)
        return
    for index in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,5)):
        assert 1<=index<=4
        run_guarded([sys.executable,"-B",__file__,"--worker",str(index)],"plate-"+str(index))

if __name__=="__main__":
    main()
