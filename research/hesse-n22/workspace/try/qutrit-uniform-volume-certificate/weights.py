"""Rational reconstruction and exact tangency constraints."""
import itertools,sys,json
from math import comb
from fractions import Fraction as F
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
from poly import P, X,Y,Z,D,template,linear,zero
J=(X,Y,Z,D)
Q=F(1,4);D0=F(3,8)
tl=F('7.75877048314363');tu=F('7.75877048314364')
assert tl*(tl-6)**2<24<tu*(tu-6)**2
ml=1/(tu-2);mu=1/(tl-2)
al=tl*(tl-6)*ml/3;au=tu*(tu-6)*mu/3
def solve(A,y):
    B=[list(row)+[t] for row,t in zip(A,y)]
    for k in range(len(B)):
        j=next(j for j in range(k,len(B)) if B[j][k])
        B[j],B[k]=B[k],B[j]
        B[k]=[v/F(B[k][k]) for v in B[k]]
        for j in range(len(B)):
            if j!=k:B[j]=[v-B[j][k]*w for v,w in zip(B[j],B[k])]
    return [r[-1] for r in B]
def collision(A,l=F(0),h=F(1),depth=0):
    assert depth<24
    c=P(A(l+(h-l)*X,0,0,0))
    n=max(i for i,j,k,m in c)
    v=[c.get((i,0,0,0),0) for i in range(n+1)]
    if all(sum(v[j]*F(comb(i,j),comb(n,j)) for j in range(i+1))<0 for i in range(n+1)):return 1
    mid=(l+h)/2
    return collision(A,l,mid,depth+1)+collision(A,mid,h,depth+1)
def derivative(W,A):
    H=(Q,Q,Q,D0)
    return [W(*H),W.deriv(3)(*H),W.deriv(0)(*H),W(Q,Q,Q,0),A(Q,0,0,0),A.deriv(0)(Q,0,0,0)]
def reconstruct():
    args=(4,3,2)
    d=json.loads((base/'coeff.json').read_text())
    z=[F(d.get(str(i),0),10**9) for i in range(217)]
    K=[9,181,0,42,1,12]
    for i in K:z[i]=F(0)
    w=template(*args)
    A=template(*args,j=(0,0,1),A=[X,X,P(1),P(0)])
    B=template(*args,j=(1,1,1),A=[P(1),P(1),P(1),P(0)])
    assert len(w)==len(A)==len(B)==len(z)
    W0=linear(w,z);A0=linear(A,z)
    L=derivative(W0,A0)
    M=list(zip(*(derivative(w[i],A[i]) for i in K)))
    for m,a in itertools.product((ml,mu),(al,au)):
        y=[0,a*D0,-m*D0,0,0,0]
        u=solve(M,[b-c for b,c in zip(y,L)])
        v=z.copy()
        for i,p in zip(K,u):v[i]=p
        assert min(v[11:])>=0 and v[11]==F(1,200) and v[12]>=F(15,100)
        assert v[13]==v[14]==0
        W=linear(w,v);H=linear(A,v)
        assert derivative(W,H)==y
        assert not linear(B,v)
        assert all(i<=5 and j<=5 and k<=5 and t<=2 for i,j,k,t in W)
        assert all(W.get((j,i,k,l))==u and W.get((i,k,j,l))==u for (i,j,k,l),u in W.items())
        P0=H(X+Q,0,0,0)
        assert all(i>=2 and j==k==l==0 for i,j,k,l in P0)
        R=P({(i-2,0,0,0):u for (i,j,k,l),u in P0.items()})
        count=collision(R(X-Q,0,0,0))
        print("collision leaves",count,"positive terms",sum(t>0 for t in v[11:]))
        yield W
if __name__=="__main__":
    W=list(reconstruct())
    for d in [0,D0]:
        f=W[0](X+Q,Y+Q,Z+Q,D+d)
        print(d,{''.join(map(str,k)):round(float(u),6)for k,u in f.items()if sum(k)<=2})
