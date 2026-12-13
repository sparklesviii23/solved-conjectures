"""Integer Bernstein proof for tilted pairs and a balanced circular distribution."""
from math import isqrt,comb,factorial
from pathlib import Path
import gzip,json
from functools import lru_cache
assert __debug__
root=Path(__file__).parent.resolve()
class P(dict):
    def __init__(self,x):
        super().__init__(x if isinstance(x,dict)else {(0,0):x})
    def __add__(self,B):
        out=P(self)
        for k,b in P(B).items():out[k]=out.get(k,0)+b
        return out
    __radd__=__add__
    def __neg__(self):return self*(-1)
    def __sub__(self,B):return self+(-B)
    def __rsub__(self,B):return B+(-self)
    def __mul__(self,B):
        out=P({})
        for (i,j),a in self.items():
            for (p,q),b in P(B).items():
                k=(i+p,j+q)
                out[k]=out.get(k,0)+a*b
        return out
    __rmul__=__mul__
X=P({(1,0):1});Y=P({(0,1):1})
@lru_cache(None)
def transform(i,j):
    assert i<=3 and j<=5
    k=factorial(3)*factorial(5)//(comb(3,i)*comb(5,j))
    return [(6*p+q,k*comb(p,i)*comb(q,j))for p in range(i,4)for q in range(j,6)]
def controls(M):
    z=[0]*24
    for (i,j),v in P(M).items():
        if v:
            for a,b in transform(i,j):z[a]+=b*v
    return z
def norm(a,b,c,d,h):
    # (|u + i v| + |u - i v|) / 2 <= h
    r=a*a+b*b+c*c+d*d
    return h>0 and r<=2*h*h and (r-h*h)*h*h<=(a*d-b*c)**2
def cell(ix,iy,m,data,params):
    unit,den,tau,F=params
    assert min(unit,den,tau,F)>0
    assert len(data)==4 and all(len(r)==6 and all(type(t)==int for t in r)for r in data)
    if not all(norm(*r[:2],*r[4:],unit)for r in data):return False
    def bilinear(a,b,c,d):return a+(b-a)*X+(c-a)*Y+(d-c-b+a)*X*Y
    u0,u1,v0=([bilinear(*s)for s in list(zip(*data))[i:i+2]]for i in [0,2,4])
    L=2**30
    M=m*m;s=ix+X;t=iy+Y
    S=s*s;T=t*t;D=M+T;W=M*D+S*T
    def w(i,j):return M*M+(M+i*i)*j*j
    a=isqrt(L*L*w(ix,iy));b=isqrt(L*L*w(ix+1,iy+1))+1
    K=4*L*(a+b)
    # sqrt(W) is between these polynomials divided by K.
    lower=4*L*L*W+4*a*b
    upper=4*L*L*W+(a+b)**2
    H=controls(unit*den*K*M*M*D)
    U1=[controls(z*(den*K*M*M)*D)for z in u1]
    U2=[controls(-(S*u0[j]+M*u1[j])*T*(den*K)*D)for j in range(2)]
    V1=[(den*S*v0[j]-tau*(S*u0[j]+M*u1[j]))*(M*K)*D for j in range(2)]
    V2=[(den*S*v0[j]-tau*M*u1[j])*T*K*D for j in range(2)]
    V1x=controls(V1[0]+unit*F*M*K*(S*(M-T)-M*D))
    V2x=controls(V2[0]+unit*F*K*(M*M*D+T*S*(M-T)))
    for Z in (lower,upper):
        V1y=controls(V1[1]-2*unit*F*M*m*s*Z)
        V2y=controls(V2[1]-2*unit*F*m*s*T*Z)
        if not all(norm(*r)for r in zip(*U1,V1x,V1y,H)):return False
        if not all(norm(*r)for r in zip(*U2,V2x,V2y,H)):return False
    return True
def readtree(field):
    params,tree=field
    assert all(type(t)==int for t in params)
    visited=0;deep=0
    def visit(i,j,m,q):
        nonlocal visited,deep
        if q[0]==0:
            assert len(q)==5
            for k,row in enumerate(q[1:]):visit(2*i+k%2,2*j+k//2,2*m,row)
        else:
            assert q[0]==1 and len(q)==2
            assert cell(i,j,m,q[1],params),(i,j,m)
            visited+=1;deep=max(deep,m)
    visit(0,0,1,tree)
    print("unit, denominator, tilt, factor",params,"cells",visited,"smallest side 1/",deep)
    return params
def allfields():
    with gzip.open(root/'coupling.json.gz','rt')as f:fields=json.load(f)
    return [readtree(t)for t in fields]
if __name__=="__main__":
    allfields()
    print("PASS")
