# (c) 2026 Vlad-Andrei Pomirleanu
"""Choose internal intervals of a training word without reference coordinates."""

from collections import Counter
import numpy as np
from theta3.partition import inside
from inputs import signature


def intervals(task,samples,lengths,rule):
    """Keep one unique interval at each available length for each observed word."""
    if task not in ("R1","Scratch") or rule not in ("interior","balanced","open"):
        raise ValueError("Invalid ribbon subset")
    groups={signature(e,task):e["feats"] for e in samples}
    words={q:v[:,:4].argmax(1).astype("u1").tobytes() for q,v in groups.items()}
    paired={q:inside(np.frombuffer(x,dtype="u1")).mates for q,x in words.items()}
    plan={q:[] for q in groups}
    for size in lengths:
        seen=Counter(w[i:i+size] for w in words.values() for i in range(len(w)-size+1))
        for q,w in words.items():
            n=len(w)
            if n<=size:
                continue
            candidates=[]
            for start in range(n-size+1):
                if seen[w[start:start+size]]!=1:
                    continue
                partners=paired[q][start:start+size]
                allocated=int(((partners>=start)&(partners<start+size)).sum())
                outer=int((partners>=0).sum())-allocated
                radial=abs(2*start+size-n)
                if rule=="interior":
                    score=(allocated-2*outer,-outer,-radial,-start)
                elif rule=="balanced":
                    score=(-outer,-radial,allocated,-start)
                else:
                    score=(-outer,radial,allocated,-start)
                candidates.append((score,start))
            if candidates:
                _,i=max(candidates)
                plan[q].append((i,size))
    return plan


def part(e,span):
    i,n=span
    if i<0 or i+n>len(e["feats"]) or n<4:
        raise ValueError("Training interval out of range")
    return dict(feats=e["feats"][i:i+n].copy(),X=e["X"][i:i+n].copy())


def choice(index,step,plan,key,period):
    """One deterministic alternate update after each complete group of steps."""
    if period<0:
        raise ValueError("Nonnegative sampling period required")
    if period==0:
        return None
    spans=plan[key]
    if not spans or (step+1)%period:
        return None
    return spans[(index+step//period)%len(spans)]

