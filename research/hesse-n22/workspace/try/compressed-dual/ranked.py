"""Certify a fixed convex combination of all-label and one-column pivot inequalities."""
from fractions import Fraction as F
from switch import data,terms
from trace_recovery import prove_cubic
def coefficients(d,v,q,k,eps,L):
    N=d*d;t=(1-v)/d;R=1/t-(d-1);K=1-(d-2)*t
    slopes=[v*L[j] if j>=k else -(1+q)*v*(eps-L[j]) for j in range(N)]
    bias=-eps
    if k:
        bias+=(1+q)*K*(R-1)*(eps-L[k-1])
    else:
        bias+=v*(1+1/q)*eps
        slopes=[x+v*(1+q)*(eps-l) for x,l in zip(slopes,L)]
    return slopes,bias
def verify(d,v,q,eps,L):
    assert eps>0 and q>0 and eps>=L[0]>=0 and L[-1]>=0 and all(a>=b for a,b in zip(L,L[1:]))
    N=d*d;w,u,A,B,_=data(d);t=(1-v)/d;R=1/t-(d-1)
    count=0
    for k in range(N+1):
        slope,bias=coefficients(d,v,q,k,eps,L)
        h=sum(slope[:k])/k if k else 0
        l=sum(slope[k:])/(N-k) if k<N else 0
        var=sum((x-h)**2 for x in slope[:k])/R+sum((x-l)**2 for x in slope[k:])
        loss=d*d*var/(4*v*B)
        count+=prove_cubic(lambda z:terms(d,v,k,z)-bias-d*(z*h+(1-z)*l)-loss,
                           max(F(0),1-F(N-k,d)),min(F(1),F(k,d)))
    return count
