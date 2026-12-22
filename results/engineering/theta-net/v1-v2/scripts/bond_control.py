# (c) 2026 Vlad-Andrei Pomirleanu
"""Calibrate local bond classes on the declared training rows only."""

from collections import defaultdict
from pathlib import Path
import numpy as np
from inputs import dataset, AUTHOR, serialize
from theta.covalent import classes
from theta.observations import incidence
from seal import LOCK

FILE = Path("protocol/bonds.json")


def estimate(samples):
    pool = defaultdict(list)
    for e in samples:
        x = e["feats"].astype("f")
        bond = incidence(len(x),list(map(tuple,e["chords"])))
        i,j,group = classes(x,bond)
        val = np.linalg.norm(e["X"][i].astype(float)-e["X"][j],axis=1)
        for k,r in zip(group,val,strict=True):
            pool[int(k)].append(float(r))
    counts = {str(k):len(v) for k,v in pool.items() if len(v)>=12}
    length = {k:float(np.float32(np.median(pool[int(k)]))) for k in counts}
    return dict(author=AUTHOR,task="R2",split="train",minimum=12,units="angstrom",
                counts=counts,lengths=length,entries=len(samples))


def verify(write=False):
    data = estimate(dataset("R2")["train"])
    text = serialize(data)
    if write:
        if LOCK.exists():
            raise ValueError("Frozen geometric constants")
        FILE.write_text(text)
    if FILE.read_text()!=text:
        raise ValueError("Invalid training medians")
    return len(data["lengths"])


if __name__=="__main__":
    from pilots import begin
    begin()
    print("Bond classes",verify(True))

