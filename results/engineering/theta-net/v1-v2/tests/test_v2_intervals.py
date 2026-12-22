# (c) 2026 Vlad-Andrei Pomirleanu
"""Training intervals use only the observed sequence."""

import pytest
import numpy as np
from segments import intervals,part,choice
from inputs import dataset,signature


@pytest.mark.parametrize("kind",("balanced","open","interior"))
@pytest.mark.parametrize("task",("R1","Scratch"))
def test_window_invariance(task,kind):
    rows=dataset(task)["train"][:8]
    altered=[dict(e,X=np.full_like(e["X"],-12.5)) for e in rows]
    sizes=(42,48,54)
    a=intervals(task,rows,sizes,kind)
    b=intervals(task,altered,sizes,kind)
    assert a==b
    present=set()
    for i,(u,v) in enumerate(zip(rows,altered,strict=True)):
        k=signature(u,task)
        for t in range(12):
            span=choice(i,t,a,k,3)
            if span is None:
                continue
            assert (t+1)%3==0
            x,y=part(u,span),part(v,span)
            assert signature(x,task)==signature(y,task)
            assert np.array_equal(x["feats"].view("u1"),y["feats"].view("u1"))
            assert not np.array_equal(x["X"],y["X"])
            present.add(span[1])
    assert present


@pytest.mark.parametrize("period",(0,1,2,3,6))
def test_interval_plan(period):
    plan={"a":[(0,42),(1,48),(3,54)],"d":[]}
    selected=[choice(101,i,plan,"a",period) for i in range(1200)]
    assert sum(v is not None for v in selected)==(1200//period if period else 0)
    assert all(choice(101,i,plan,"d",period) is None for i in range(12))
    if period:
        assert set(s for s in selected if s)==set(plan["a"])


def test_period_domain():
    with pytest.raises(ValueError):
        choice(0,0,{"a":[]}, "a",-1)

