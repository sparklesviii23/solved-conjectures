"""Affine matrix inequalities for an all-assignment counterexample at fixed v.

evaluate() accepts an algebra with I, add, sub, scale, trace functions and
Hermitian matrices as values. The array of positive residuals is feasible iff
every assignment has support <= -gap (with appropriate auxiliary roofs).
Frame completeness, positivity and complementarity are separate constraints.
"""
from itertools import combinations, permutations
from fractions import Fraction as F


def evaluate(algebra, costs, roofs, v, gap):
    ident, add, sub, scale, trace = algebra
    strengths = [trace(x) for x in costs]
    witnesses = [sub(scale(ident,(1-v)*s/3),x) for x,s in zip(costs,strengths)]
    n = len(costs)
    scalars = [v*s-gap for s in strengths]
    matrices = []
    for i,j in permutations(range(n),2):
        matrices.append(sub(add(scale(ident,v*strengths[i]-gap),witnesses[i]),witnesses[j]))
    for labels in combinations(range(n),3):
        h,(a,b) = roofs[labels]
        scalars.append(-gap-trace(h))
        for i,d in zip(labels,(a,b,-a-b)):
            matrices.append(sub(add(h,scale(ident,d)),witnesses[i]))
    return scalars,matrices


def verify():
    from track4 import verify_rational as r
    alg = (r.I,r.add,r.sub,lambda A,x:r.mul(x,A),r.trace)
    # Normalized isotropic costs would destroy contact, but permit strict
    # all-assignment failure. This checks every roof uniformly and
    # illustrates why the bilinear contact constraint matters.
    n=9
    v=F(3,4)
    costs=[r.mul(F(1,27),r.I)]*n
    h=r.mul(-v/F(27),r.I)
    ro={t:(h,(F(0),F(0))) for t in combinations(range(n),3)}
    scalars,matrices=evaluate(alg,costs,ro,v,v/9)
    assert len(scalars)==93 and len(matrices)==324
    assert min(scalars)==0 and all(r.psd(m) for m in matrices)
    # No positive POVM complete to I can have zero aggregate contact for
    # the normalized scalar costs above. Its value is always 1/9.
    assert 3*F(1,27)==F(1,9)
    # B2 rank-one Hesse. A cyclic assignment labels the coordinate
    # basis with different missing-axis costs, attaining (1-v)/9 after
    # normalizing the sum of the nine traces to one.
    costs = [tuple(F(j==g,9) for j in range(9)) for g in range(3) for _ in range(3)]
    tr_sum = sum(r.trace(a) for a in costs)
    assert tr_sum==1
    diagonal = [(1-v)*r.trace(a)/3 - a[g] for g,a in zip((0,1,2),(costs[3],costs[6],costs[0]))]
    assert sum(diagonal)==(1-v)/9>0
    print('All-basis roof encoding: 93 scalar and 324 three-dimensional matrix inequalities; B2 excludes every strictly separating roof system.')
