"""Perturbation of the exact interval certificate, uniformly in the weight parameter."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import runpy,sys
g=runpy.run_path(str(Path(__file__).with_name('verify.py')))
cert,Q,r,trip=(g[k] for k in ('cert','Q','r','trip'))
real,trans,det,vec,mul=(g[k] for k in ('real','trans','det','vec','mul'))
def sqrt_lo(x):
    return F(isqrt((x*10**24).__floor__()),10**12)
def ceil(x):
    return F(-((-x*10**9).__floor__()),10**9)
limits=[]
cap=F(1,1000)
for block in cert['intervals']:
    slopes=[F(0)]*8
    for t,choices in zip(trip,block['rows']):
        D=det(real(trans([r[i] for i in t])))/27
        d=sqrt_lo(D);u=d+F(1,10**12)
        # Changes in the two remaining weights and in the squared unit-column determinant.
        ds=2*(F(1,2)+cap)*(u+3*cap)**2 + F(3,4)*(2*u+3*cap)
        total=sum(F(w) for k,w,v in choices)
        for k,w,v in choices:
            if k==48:
                L=32/d;labels=t
            else:
                a,b,h=[t[(k//16+j)%3] for j in range(3)]
                V=vec(v);U=mul(Q[a],V)
                L=2+4*(sqrt_lo(mul(trans(V),V)[0][0])+F(1,10**12))/sqrt_lo(mul(trans(U),U)[0][0])
                labels=(b,h)
            for i in labels:
                slopes[i]+=ceil(F(w)/total*(ds+D*(4+L)/4))
    limits.append((F(1,12)-F(block['bound'],100000))/max(slopes))
limit=min(cap,*limits)
rho=F((limit*10**9).__floor__(),10**9)
if 'wide' in sys.argv:rho+=F(1,10**9)
assert 0<rho<limit
print('EXACT_GEOMETRY_RADIUS',rho)
