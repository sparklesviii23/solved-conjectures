# (c) 2026 Vlad-Andrei Pomirleanu
"""Exercise target substitution at cropped and streamed orders."""

import numpy as np
import pytest
from theta_scramble import check
from theta.model import initialize
from inputs import dataset,signature
from segments import intervals,part


@pytest.mark.parametrize("task",("A","R1","Scratch"))
def test_streamed_replacement(device,task):
    from words import planted
    from extreme import make
    n=4097
    item=make(n) if task=="A" else planted(n)
    item["X"]=np.arange(3*n,dtype=np.float32).reshape(n,3)
    w=device.convert(initialize(1))
    row=check(device,task,item,w,-4.)
    assert row["n"]==n and row["changed_bits"]==0 and min(row["bytes"])>0
    assert len(set(map(tuple,row["sha256"])))==1


@pytest.mark.parametrize("task",("R1","Scratch"))
@pytest.mark.parametrize("n",(42,48,54))
def test_interval_replacement(device,task,n):
    data=dataset(task)["train"]
    plan=intervals(task,data,(n,),"interior")
    e=next(row for row in data if plan[signature(row,task)])
    interval,=plan[signature(e,task)]
    w=device.convert(initialize(1))
    sample=part(e,interval)
    row=check(device,task,sample,w,-4.)
    assert row["n"]==n and row["changed_bits"]==0 and min(row["bytes"])>0
    assert len(set(map(tuple,row["sha256"])))==1

