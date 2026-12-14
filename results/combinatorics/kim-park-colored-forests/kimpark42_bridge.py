"""Kim–Park v1 Conjecture 4.2 finite bridge for contour bound.
Run CPython 3.10+ with assertions enabled; no dependencies.
"""
from fractions import Fraction as Q

def forest_counts(m,N):
    """m finite positive or None for unlimited occupancy.
    Return arrays F and A=T/x through degree N.
    """
    sigma=[0]*(N+1)
    if m:
        S=[[1]+[0]*N for j in range(m+1)]
        # Actually S[0] has just the constant term, as desired.
        F,A=S[1],S[m]
    else:
        F=[1]+[0]*N
        A=[1]+[0]*N
        tau=[0]*(N+1)
    for n in range(1,N+1):
        for k in range(n,N+1,n):
            sigma[k]+=n*A[n-1]
        F[n],r=divmod(sum(sigma[j]*F[n-j] for j in range(1,n+1)),n)
        assert not r
        if m:
            for j in range(2,m+1):
                S[j][n],r=divmod(sum(F[d]*S[j-i][n-i*d]
                        for i in range(1,j+1) for d in range(n//i+1)),j)
                assert not r
        else:
            for k in range(n,N+1,n):
                tau[k]+=n*F[n]
            A[n],r=divmod(sum(tau[j]*A[n-j] for j in range(1,n+1)),n)
            assert not r
    return F,A

def bridge(N=639,M=7):
    G,C=forest_counts(None,N)
    assert G[:6]==[1,1,2,5,14,42]
    for m in range(3,M+1):
        F,A=forest_counts(m,N)
        if m==3:
            assert F[:10]==[1,1,2,5,14,41,129,421,1418,4891]
            assert A[:9]==[1,1,3,8,24,73,241,801,2760]
        lo=G if m==M else F
        hi=C if m==M else A
        assert all(A[k]>2*lo[k] for k in range(11,N+1))
        assert all(hi[k]<3*F[k] for k in range(N+1))
        l=min(range(11,N+1),key=lambda k:Q(A[k],lo[k]))
        h=max(range(N+1),key=lambda k:Q(hi[k],F[k]))
        print(m if m<M else f">={m}", "lower-min",l, float(Q(A[l],lo[l])),
              "upper-max",h,float(Q(hi[h],F[h])),flush=True)
if __name__=="__main__":bridge()
