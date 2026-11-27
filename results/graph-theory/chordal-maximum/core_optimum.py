"""Triangle-tree dynamic program for the fixed 132-vertex core, independent of the mask verifier."""
from math import inf
import sys

from branch_dp import best, summaries, width
from mixed_branch import closure


def fan_branch(k=6,far_pages=100):
    leaf=((),())
    arm=()
    for pages in [far_pages]+[1]*(k-1):
        arm=(((leaf,)*pages,arm),)
    return ((arm,()),)


def optimum(show_table=False):
    tree=fan_branch()
    assert width(tree)==14
    # The admissible main cycle is represented by its two terminal distances.
    g=17
    winners=[-1,-1]
    cross=[(0,2),(0,3),(1,2),(1,3)]
    for mask in range(16):
        local=[-1,-1]
        arcs=[(1,0,1),(0,1,g)]
        for i,(x,y) in enumerate(cross):
            arcs.append((y,x,1) if mask>>i&1 else (x,y,1))
        for f,r in summaries(tree):
            d=closure(4,arcs+[(2,3,f),(3,2,r)])
            if d[0][1]!=g:
                continue
            labels=(d[0][2],d[0][3],d[2][1],d[3][1])
            gate_score=sum(1+k for k in labels if k!=inf)
            for deficient,inside in enumerate(best(tree,(f,r),*labels)):
                if inside>=0:
                    idx=bool(deficient or inf in labels)
                    local[idx]=max(local[idx],gate_score+inside)
        if show_table:
            print(mask,*local)
        winners=[max(x,y) for x,y in zip(winners,local)]
    return winners


if __name__=='__main__':
    if '--local' in sys.argv:
        state=best(fan_branch(),(1,inf),0,0,0,0)
        print('fixed-summary diagnostic (attached, deficient)',state)
        assert state==(2136,2231)
    result=optimum('--table' in sys.argv)
    print('branch optima [strong, deficient]',result)
    assert result==[6244,6321]
