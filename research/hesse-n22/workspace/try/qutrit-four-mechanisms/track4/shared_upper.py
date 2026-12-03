"""Algebraic enclosures for the signed-cost benchmark at m=63/100."""
from itertools import combinations
from fractions import Fraction as F
from . import verify_rational as r
from .cut_archive import sqrt_interval


def check(roofs):
    flux = tuple(F(x,100) for x in (48,35,63))
    strengths = [F(63,100)] + [F(1187,1150)]*8
    P,A = [],[]
    # Only sqrt(a*b) and sqrt(3*a*b) need enclosures. Rounding each down
    # perturbs each off-diagonal component by <= 1e-24. Operator error <1e-22.
    for g in range(3):
        i,j = (g+1)%3,(g+2)%3
        aa,bb = flux[i],1-flux[j]
        a,b = aa/(aa+bb),bb/(aa+bb)
        z,z3 = sqrt_interval(a*b)[0], sqrt_interval(3*a*b)[0]
        e = F((48,50,49)[g],100)
        for k in range(3):
            p = [F(0)]*9
            p[i],p[j] = a,b
            off = 3+2*[(0,1),(0,2),(1,2)].index(tuple(sorted((i,j))))
            p[off] = z if k==0 else -z/2
            p[off+1] = (0,-1,1)[k]*(1 if i<j else -1)*z3/2
            axis = tuple(F(h==g) for h in range(9))
            cost = r.add(r.mul(e,r.sub(r.I,p)),r.mul(1-2*e,axis))
            P.append(p)
            A.append(r.mul(strengths[3*g+k],cost))
    den = 10**10
    eps = F(1,10**22)
    lower_cost = []
    assert len(roofs)==84
    for (hs,ds),t in zip(roofs,r.TRIPLES):
        h = tuple(F(x,den) for x in hs)
        d = [F(x,den) for x in ds]
        assert len(h)==9 and len(d)==3
        for j,shift in zip(t,d):
            assert r.psd(r.sub(r.sub(A[j],h),r.mul(shift+eps,r.I)))
        lower_cost.append(max(0,r.trace(h)+sum(d)))
    # True triple sum is PSD with norm <= 3. The nominal sum differs by
    # <= 3 eps in norm, so eigenvalue telescoping bounds determinant error
    # by 3*(3 eps)*4^2 < 150 eps.
    ds = [r.determinant(r.add(P[i],r.add(P[j],P[k]))) for i,j,k in r.TRIPLES]
    zl,zu,n = F(0),F(0),F(0)
    for i,j,k in r.PARTS:
        wl,wu = F(1),F(1)
        for index in (i,j,k):
            wl *= max(0,ds[index]-150*eps)
            wu *= min(1,ds[index]+150*eps)
        zl+=wl
        zu+=wu
        n+=wl*(lower_cost[i]+lower_cost[j]+lower_cost[k])
    assert zl>0
    # The threshold of the signed score is 1-3*C/sum_i s_i.
    return 1-3*n/(zu*sum(strengths))
