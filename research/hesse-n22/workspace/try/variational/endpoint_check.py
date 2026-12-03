"""Exact checks at finite diagnostic endpoints; these do not test stationarity."""
from fractions import Fraction as F
from itertools import combinations
from replay_h2 import pd,add,sub,times,conj,total,mul,norm
from geometry import project,eye_diff
L=10**10
def eye(k):return [[(k*(i==j),0) for j in range(3)] for i in range(3)]
def plus(a,b):return [[add(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]
def minus(a,b):return [[sub(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]
def sc(a,k):return [[times(x,k) for x in r] for r in a]
def tr(a):return sum(a[i][i][0] for i in range(3))
def hs(a,b):return sum(mul(conj(x),y)[0] for r,s in zip(a,b) for x,y in zip(r,s))
def herm(a):
    assert all(tuple(a[i][j])==conj(a[j][i]) for i in range(3) for j in range(3))
    return a
def pad(matrices):
    for k in range(30):
        delta=1<<k
        try:
            for a in matrices:pd(plus(a,eye(delta)),0)
        except AssertionError:continue
        return delta
    raise ValueError('No positive majorant within the search range')
def test(rec):
    f=rec['f'];n=len(f);E=[project(v) for v in f];t=[F(tr(A),L**2) for A in E]
    S=eye(0)
    for A in E:S=plus(S,A)
    d=F(norm(eye_diff(S,L*L)),L*L);assert d<F(1,100000)
    # Exact input rays are the Parseval whitening of the rounded rays.
    e=[4*d*m for m in t]
    W=list(map(herm,rec['W']));cap=None
    seen=set()
    for ix,raw,ts in rec['dual']:
        ix=tuple(ix);assert ix not in seen;seen.add(ix)
        Y=herm(raw)
        Y=plus(Y,eye(pad([minus(plus(Y,eye(h)),W[j]) for j,h in zip(ix,ts)])))
        for j,h in zip(ix,ts):pd(minus(plus(Y,eye(h)),W[j]),0)
        b=F(tr(Y)+sum(ts),L)
        if len(ix)==2:assert ts==[0,0]
        cap=b if cap is None else max(cap,b)
    assert seen==set(combinations(range(n),2))|set(combinations(range(n),3))
    noise=sum(F(tr(w),3*L)*m for w,m in zip(W,t))
    sig=sum(F(hs(w,a),L**3) for w,a in zip(W,E))
    err=sum(3*F(norm(w),L)*h for w,h in zip(W,e))
    assert sig-noise>2*err
    hi=(cap-noise+err)/(sig-noise-2*err)
    out,mass=primal_blocks(n,rec)
    v=F(rec['v'],L);assert 0<v<1 and all(m>3*h for m,h in zip(t,e))
    ratio=F(0)
    for a,m,h,A in zip(E,t,e,out):
        diff=minus(plus(sc(a,v/L**2),eye((1-v)*m/3)),sc(A,F(1,mass)))
        ratio=max(ratio,15*(norm(diff)+h)/(m-3*h))
    lo=v/(1+ratio)
    assert hi-lo<F('.001') and hi<F('.811')
    return lo,hi

def primal_blocks(n,rec):
    out=[eye(0) for _ in range(n)];mass=0
    for ix,w,aa in rec['primal']:
        slack=2500;w=max(0,w);remaining=eye(w);parts=[]
        for a in aa:
            herm(a)
            if len(ix)==3:a[2][2][0]+=w-tr(a)
            remaining=minus(remaining,a);parts.append(a)
        parts.append(remaining);slack=pad(parts);mass+=w+len(ix)*slack
        for j,a in zip(ix,parts):
            A=plus(a,eye(slack));pd(A,0)
            if len(ix)==3:assert tr(A)==w+3*slack
            out[j]=plus(out[j],A)
    return out,mass
