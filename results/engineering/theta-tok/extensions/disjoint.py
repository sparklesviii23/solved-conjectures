#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Secondary analysis of the fixed four-symbol predictions. No refit or new inference."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()

from collections import defaultdict
from statistics import mean
import numpy as np
from common import OUT, AUTHOR, checksum, read, record, digest, run_guarded
from enrollment import check
from words_eval import load_words, SEEDS, KEYS
from datasets import require

TASKS=("R1","Scratch")
OUTPUT=OUT/"supplement/disjoint.json"

def identity(row):
    x=np.ascontiguousarray(row["feats"][:,:4],"f")
    if not np.array_equal(x,np.eye(4)[x.argmax(1)]):
        raise ValueError("Noncanonical observation")
    return checksum(x)

def score(data,keep):
    clusters=[k for k in data["clusters"] if k["cluster"] in keep]
    entries=[r for r in data["entries"] if r["cluster"] in keep]
    assert len(keep)==len(clusters) and len(entries)==sum(k["multiplicity"] for k in clusters)
    hits,true,calls=(sum(int(k["contacts"][field]) for k in clusters)
                     for field in ("hits","pairs","calls"))
    assert hits<=min(true,calls)
    per_word=defaultdict(list)
    for row in entries:
        per_word[row["cluster"]].append(row["rmsd"])
    return dict(words=len(keep),entries=len(entries),sites=sum(k["order"] for k in clusters),
        rmsd=mean(row["rmsd"] for row in entries),
        word_rmsd=mean(mean(v) for v in per_word.values()),
        edge_mae=mean(row["edge_mae"] for row in entries),
        reflected=mean(int(row["reflected"]) for row in entries),
        true=true,calls=calls,hits=hits,precision=hits/max(1,calls),recall=hits/max(1,true),
        f1=2*hits/max(1,true+calls))

def analyze():
    require()
    out=dict(phase="exploratory",lock=check(),inputs={},cases={},source=digest(__file__))
    sets={name:{part:{identity(row) for row in rows}
                for part,rows in load_words(name).items()} for name in TASKS}
    for task in TASKS:
        held=sets[task]["test"]
        # The transfer estimator uses R1. Other estimators draw from the named task.
        pools={name+"_"+part:sets[name][part] for name in sorted({task,"R1"})
               for part in ("train","val")}
        removed={key:sorted(held&values) for key,values in pools.items()}
        keep=held-set().union(*pools.values())
        assert not any(keep&s for s in pools.values()) and keep
        case=dict(original=len(held),kept=sorted(keep),intersections=removed,methods={})
        for method in KEYS:
            rows=[]
            for seed in SEEDS:
                f=OUT/"t4"/f"{task}_{method}_{seed}.json"
                out["inputs"][f.name]=digest(f)
                obj=read(f)
                assert {e["cluster"] for e in obj["clusters"]}==held
                base=score(obj,held)
                for k in ("rmsd","edge_mae","reflected","f1","recall","precision"):
                    assert abs(base[k]-obj["score"].get(k,obj["score"]["contacts"].get(k)))<1.e-10
                rows.append(dict(score(obj,keep),seed=seed))
            case["methods"][method]=dict(seeds=rows,
                mean={k:mean(r[k] for r in rows) for k in rows[0] if k!="seed"})
        out["cases"][task]=case
        print(task,case["original"],"distinct observations,",len(keep),"retained,",
              case["methods"]["raw"]["mean"]["entries"],"references")
    return out

if __name__=="__main__":
    if "--worker" not in sys.argv:
        run_guarded([sys.executable,"-B",__file__,"--worker",*sys.argv[1:]],"disjoint")
    elif "--write" in sys.argv:
        record(OUTPUT,analyze())
    else:
        assert read(OUTPUT)==dict(analyze(),author=AUTHOR)
        print("Disjoint subset verified.")
