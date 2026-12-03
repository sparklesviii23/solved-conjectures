"""A rational zero-SDP sufficient test using any rank-one orthogonal basis."""
from fractions import Fraction as Q
from itertools import combinations
def mm(A,B):return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def add(A,B):return [[x+y for x,y in zip(r,c)] for r,c in zip(A,B)]
def scale(A,t):return [[x*t for x in r] for r in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def passed(effects,basis,v,u):
    # Real rational specialization for replay. The same Hermitian bound uses
    # a complex row-sum norm or exact principal minors on a complex frame.
    for E in effects:
        L=scale(E,0)
        for P in basis:L=add(L,mm(mm(P,E),P))
        delta=add(L,scale(E,-1))
        error=max(sum(map(abs,row)) for row in delta)
        if v/u*error>(1-v)*tr(E)/3:return False
    return True
def verify():
    I=[[Q(i==j) for j in range(3)] for i in range(3)]
    proj=lambda r:[[x*y for y in r] for x in r]
    basis=list(map(proj,I))
    rows=[list(map(lambda a:c*a,r)) for c,r in [(Q(3,5),I[0]),(Q(4,5),I[0]),(Q(3,5),I[1]),(Q(4,5),I[1]),(1,I[2])]]
    for j,k in [(0,2),(1,4),(3,4)]:
        t=Q(1,20000);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
        rows[j],rows[k]=[c*x+s*y for x,y in zip(rows[j],rows[k])],[c*y-s*x for x,y in zip(rows[j],rows[k])]
    E=list(map(proj,rows))
    assert all(sum(A[i][j] for A in E)==I[i][j] for i in range(3) for j in range(3))
    assert passed(E,basis,Q(".95"),Q(74377460209,110940450000))
    print("Zero-SDP pinching filter: rational five-ray example passes at 0.95.")
