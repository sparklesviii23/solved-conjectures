"""Aggregate equal-polar certificate in pair data only. Normalize each nonzero cost by its own trace."""
from fractions import Fraction as F
from itertools import combinations
from envelope import (NODES, OFFSET, SLOPE, GEO_PENALTY, DET_PENALTY, NODE_PENALTY,
                      LOW, ISO, HIGH, label, node_error, target_det)


def row_bounds(c,x,p):
    """Return normalized per-label bounds. The theorem requires realizable Parseval contact data."""
    I=range(len(c))
    assert sum(c)==3 and all(0<ci<=1 for ci in c)
    potential=sum(c[i]*c[j]*x[i][j]**2 for i in I for j in I)-F(3,2)
    assert potential>=0
    angle=lambda i,j:(x[i][j]-F(1,4))**2
    all_angles=sum(c[j]*c[k]*angle(j,k) for j,k in combinations(I,2))
    result=[]
    for i in I:
        others=[j for j in I if j!=i]
        assert x[i][i]==1 and p[i][i]==0
        assert sum(c[j]*x[i][j] for j in I)==1
        assert sum(c[j]*p[i][j] for j in I)==1
        det_est=1-2*sum(c[j]*p[i][j]**2 for j in I)
        C=3-c[i]
        from_edge=all_angles-sum(c[i]*c[j]*angle(i,j) for j in others)
        total=SLOPE+GEO_PENALTY*from_edge
        features={t:[label(t,p[i][j])**2 for j in I] for t in NODES}
        sums={t:sum(c[j]*values[j] for j in others) for t,values in features.items()}
        for t in NODES:
            for u in NODES:
                coeff=OFFSET.get(tuple(sorted((t,u))),F(0))
                diagonal=sum(c[j]**2*features[t][j]*features[u][j] for j in others)
                total+=coeff*(sums[t]*sums[u]-diagonal)/2
        for j in others:
            v=p[i][j]
            det_bound=2*(det_est-target_det(v))**2+8*potential
            total+=c[j]*(C-c[j])*(GEO_PENALTY*angle(i,j)+NODE_PENALTY*node_error(v)+DET_PENALTY*det_bound)
        result.append(total)
    return result


def edge_index(i,j):
    return F(1) if i==j else F(1,4)


def hesse_profile(low,high):
    c=[F(1,3)]*9
    x=[[edge_index(i,j) for j in range(9)] for i in range(9)]
    p=[[F(0) if i==j else (low if i//3==j//3 else high) for j in range(9)] for i in range(9)]
    return c,x,p


def verify_rows():
    # Tensor contraction in the eigenbasis of a trace-one rank-at-most-two cost.
    # These polynomials have degree two, so three exact evaluations identify them.
    for e in (F(0),F(1,3),F(1,2)):
        sym_trace=e*e+(1-e)**2+e*(1-e)
        assert 1-sym_trace==e*(1-e)
    for low,high,expected in [(ISO,ISO,F(179,2250)),(LOW,HIGH,F(1463,18000))]:
        c,x,p=hesse_profile(low,high)
        assert row_bounds(c,x,p)==[expected]*9
        for m in (F(1,7),F(3,7),F(1)):
            s=[m]+[(9-m)/8]*8
            assert sum(ci*si for ci,si in zip(c,s))==3
            assert sum(ci*si*expected for ci,si in zip(c,s)) < F(1,4)
    # Exact pair-only obstruction for the unsplit polynomial on a nearby spectrum.
    c,x,p=hesse_profile(F(3,10),F(2,5))
    assert min(row_bounds(c,x,p))>1
    print('Frame-level pair-only polynomial: rows 179/2250 and 1463/18000; both below 1/12.')
    print('Unsplit polynomial exceeds one on each row of the e=2/5 control.')


if __name__=='__main__':
    verify_rows()
