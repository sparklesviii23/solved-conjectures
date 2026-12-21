# (c) 2026 Vlad-Andrei Pomirleanu
"""Conditions for qualification. Each corrupted record goes through the same validators."""
from collections import Counter
import dataclasses,math,os,re,zipfile
from pathlib import Path
from custody import digest
from seal import ROOT,require,paths,TOOLS,validate_list,inventory
from inputs import AUTHOR,read,SETS,save
from storage import load_weights,signature

DEV=ROOT/"results/development"
PHASE=ROOT/"results/phase"
ENGINES=("metal","mlx","cpu")
PARAMS=ROOT/"protocol/parameters.json"
def valid_hash(h):
    return isinstance(h,str) and re.fullmatch("[0-9a-f]{64}",h) is not None

def positive(v):
    return type(v) is int and v>0
def bounded(v,hi):
    return type(v) in (float,int) and 0<=v<hi

def memory(r):
    require(r["author"]==AUTHOR and r["watch_seconds"]==.002 and positive(r["checks"]),"Guard ticks")
    require(r["denied"]==0 and r["offline"] is True and r["charge_usd"]==0,"Local execution")
    require(r["limit"]==9500000000 and r["stop"]==9250000000,"Memory ceiling")
    require(all(positive(r[k]) for k in ("combined_peak","rss_peak")) and
            0<=r["active_with_cache_peak"]<=r["combined_peak"] and
            r["rss_peak"]<=r["combined_peak"]<r["stop"],"Combined memory limit")

def parameters():
    from theta3.config import Config
    from theta3.model import initialize,count
    def numbers(v):
        if isinstance(v,dict):return sum(map(numbers,v.values()))
        if isinstance(v,(list,tuple)):return sum(map(numbers,v))
        return int(isinstance(v,(bool,float,int)))
    c=read(ROOT/"protocol/criteria.json")
    parts={name:numbers(read(ROOT/"protocol"/(name+".json"))) for name in ("bonds","prior","contacts","ribbon")}
    parts.update(config=numbers(dataclasses.asdict(Config())),optimizer=numbers(c["optimizer"]),
                 cadence=numbers(c["cadence"]),embedding=256)
    weights=initialize(0)
    train=count(weights)
    total=train+sum(parts.values())
    require(train==c["trainable"]==748160 and 740000<=total<=765000,"Parameter envelope")
    return dict(author=AUTHOR,trainable=train,control=sum(parts.values()),total=total,controls=parts,
                matrices={k:int(v.size) for k,v in weights.items()},
                convention="All numeric entries of the four calibration records, configuration, optimizer, cadence and fixed 16 by 16 pointwise map. Includes redundant counts and switches.")

def scan(public=False):
    import json
    pattern=read(ROOT/"protocol/scan.json")
    expected=r"(?i)\b([a]i|[l]lms?|[a]gents?|[c]hatgpt|[o]penai|[c]odex|[c]laude|[p]rompts?|[a]ssistants?|[a]stra|[n]eurips)\b|/[U]sers/"
    require(pattern["pattern"]==expected and pattern["match_limit"]==0,"Text filter")
    rule=re.compile(expected)
    checked=Counter()
    for name in sorted(paths(public,pre=True)):
        p=ROOT/name
        ext=p.suffix
        require(rule.search(name) is None,"Inventory spelling")
        if ext==".npz":
            with zipfile.ZipFile(p) as z:
                require(z.comment==AUTHOR.encode() and len(z.namelist())==len(set(z.namelist()))>0,"Archive comment")
                require(all(s.endswith(".npy") and not rule.search(s) and "/" not in s for s in z.namelist()),"Archive entry")
                require(z.testzip() is None,"Archive CRC")
        elif ext in (".pdf",".png"):
            require(public,"Unexpected pre-lock figure")
        else:
            if ext in (".dylib",".mlmodel"):text=p.read_bytes().decode("utf-8","replace")
            else:text=p.read_text()
            require(AUTHOR in text and rule.search(text) is None,"Attribution or text filter in "+name)
            if ext==".json":
                require(read(p).get("author")==AUTHOR,"Record owner "+name)
            if ext==".py":compile(text,name,"exec")
        checked[ext]+=1
    for name in TOOLS:
        require((ROOT/name).is_file() and os.access(ROOT/name,os.X_OK),"Executable bit "+name)
    return dict(author=AUTHOR,files=sum(checked.values()),checks=dict(checked),matches=0)

def dev_history():
    rows=sorted(DEV.glob("run??"))
    startup=sorted(DEV.glob("startup*.json"))
    for path in startup:
        a=read(path)
        require(a["author"]==AUTHOR and a["stage"]=="bootstrap" and not a["numerical"] and a["status"]==1,"Startup ledger")
    require(1<=len(rows)+len(startup)<=12,"Development budget")
    end=0
    peak=0
    for i,folder in enumerate(rows,1):
        a,b=[read(folder/(name+".json")) for name in ("start","end")]
        require(folder.name==f"run{i:02}" and i==a["number"] and a["stage"]==b["stage"] and
                end<=a["time_ns"]<=b["end_ns"] and valid_hash(a["version"]) and valid_hash(b["version"]),"Run ordering")
        end=b["end_ns"]
        memory(b["memory"])
        peak=max(peak,b["memory"]["combined_peak"])
    return rows[-1],len(rows)+len(startup),peak

def scalar_cases(r):
    labels=r["labels"]
    require(r["count"]==len(set(labels))==len(labels)>=540 and not r["failures"],"Unit cases")
    require(r["mirror_pairs"]==r["expected_pairs"]==72 and valid_hash(r["integer_digest"]),"Mirrors or lattice")
    for k in ("mixed matrix","left derivative","right derivative"):
        require(bounded(r["maximum"][k],2.e-6),"Contraction bound")

def ring(r):
    from tests.interval import interval
    from tests.algebra import integer_bound
    require(r["params"]==748160 and r["integer_changes"]==0 and bounded(r["gauge"],1.e-6),"Shear or gauge")
    require(r["positive_range"]==integer_bound() and r["positive_range"]["headroom"]>0,"Signed word bound")
    require(r["sinkhorn"]["unit"]==10**30 and r["sinkhorn"]==interval(),"Integer normalization")

def subnormal(r):
    require(r["count"]==16777214 and r["bit_errors"]==0 and r["band_count"]==23 and valid_hash(r["sha256"]),"Subnormal sweep")

def direction(r,mode,label):
    require(r["author"]==AUTHOR and r["label"]==label and label.startswith(mode+"/"),"Direction label")
    require(positive(r["n"]) and r["n"]<=512 and r["pass_strict"] is True,"Support")
    require("X" in r["outputs"] and len(r["gradients"])>=35 and not r["failed_gradients"] and not r["failed_outputs"],"Missing fields")
    for name in ("gradient","output"):
        items=r[name+"s"]
        require(all(bounded(x,1.e-5) for x in items.values()) and max(items.values())==r["max_"+name],"Direction error")
    require(r["identical"]==bool(not r["different"]),"Equality flag")

def parity(r,mode):
    from itertools import permutations
    expected=[f"{mode}/{t}-{j}/{a}/{b}" for t in SETS for j in range(6 if t=="A" else 2) for a,b in permutations(ENGINES,2)]
    require(r["mode"]==mode and r["passed"] is True and r["checks"]==len(r["cases"])==84 and not r["repeat_mismatch"],"Direction count")
    for case,label in zip(r["cases"],expected,strict=True):direction(case,mode,label)
    for k in ("gradient","output"):
        require(r["worst_"+k]==max(q["max_"+k] for q in r["cases"]),"Directional maximum")

def section(r,n):
    a=r["fields"]
    require(a["rows"]==n and a["coordinates"]==n*16*30 and a["radial_slots"]==n*16 and
            a["mode_coordinates"]==256*n and a["halo_reciprocal"] is True and
            a["materialized_max_rows"]==4096 and a["changed_fields"]==a["lattice_changes"]==0,"Field test")
    require(math.isfinite(r["derivative_norm"]) and r["derivative_norm"]>0,"VJP support")
    for row,w in zip(r["widths"],(64,1024,4096),strict=True):
        require(row["width"]==w and row["n"]==n and row["forward_bits"]==0 and
                bounded(row["gradient"],5.e-7) and bounded(row["contracted_derivative"],5.e-7) and
                row["loss"]==row["reference_loss"]>0,"Slab comparison")
        q=row["allocation"]
        require(q["arena_bytes"]==w*8192 and q["tile_allocations"]==0 and
                q["tile_visits"]==2*((n+w-1)//w),"Arena dimensions")

def certificates(folder):
    from theta3.model import initialize
    a=lambda k:read(folder/(k+".json"))
    fields=a("end")
    require(a("start")["version"]==fields["version"] and fields["stage"]=="final" and fields["errors"]==[] and all(fields["checks"].values()),"Unsuccessful qualification")
    counts={}
    lattice=set()
    bits=set()
    for engine in ENGINES:
        x=a("cases_"+engine)
        scalar_cases(x);ring(a("ring_"+engine))
        y=a("subnormal_"+engine)
        subnormal(y)
        lattice.add(x["integer_digest"]);bits.add(y["sha256"])
        counts[engine]=x["count"]
    require(len(lattice)==len(bits)==1 and sum(counts.values())>=1620,"Backend mismatch")
    for n in (4160,8255):section(a(f"section{n}"),n)
    fit=read(PHASE/"fit.json")
    require(fit["trainable"]==748160 and len(fit["steps"])==160 and fit["teleports"]==1 and
            fit["initial"]==signature(initialize(0)) and fit["fitted"]==signature(load_weights(PHASE/"fitted.npz"))==a("fit")["digest"],"Fit register")
    for i,(task,j,cost) in enumerate(fit["steps"]):
        require(task==SETS[i%5] and j>=0 and math.isfinite(cost),"Fitted update")
    rows=[a(mode) for mode in ("initial","fitted")]
    for mode,r in zip(("initial","fitted"),rows,strict=True):
        parity(r,mode)
        require(fit[mode]==r["weights"],"Parity weights")
    ref=a("cpu_reference")
    require(ref["n"]==256 and all(bounded(ref[k],1.e-5) for k in ("gradient","forward","compact","objective")),"Direct pullback")
    ribbon=a("ribbon")
    require((ribbon["first"],ribbon["last"],ribbon["bit_changes"])==(18,15,0),"Planted word")
    lift=a("native")["lift"]
    require(lift.get("repeat") is True and lift["change"]>0,"Inference branch")
    cfg=read(ROOT/"protocol/contacts.json")
    for task in ("R1","Scratch"):
        entry=cfg["tasks"][task]
        require(len(entry["folds"])==5 and sum(f["assessed"] for f in entry["folds"])==entry["groups"],"Grouped calibration")
    port=a("portable")["rows"]
    require(len(port)==4 and all(bounded(q["gradient"],1.e-5) and bounded(q["weight"],1.e-5)
                and q["forward"] is None for q in port),"Portable transport")
    require(parameters()==read(PARAMS),"Parameter count")
    return dict(author=AUTHOR,counts=counts,subnormals=16777214,bit_changes=0,integer_digest=lattice.pop(),
                signed_digest=bits.pop(),parameters=parameters()["total"],directions=sum(x["checks"] for x in rows),
                worst_gradient=max(x["worst_gradient"] for x in rows),worst_output=max(x["worst_output"] for x in rows),
                repeats=0,matrix=max(a("cases_"+e)["maximum"]["mixed matrix"] for e in ENGINES))
