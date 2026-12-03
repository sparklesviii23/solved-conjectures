"""Algebraic scalar witness and second-order variation at Hesse."""
from fractions import Fraction as F
from math import isqrt
from .verify_rational import PARTS,TRIPLES,frame,determinant,add,mul,sub,pair,I,mass_intervals

class B:
    def __init__(self,a,b=None):
        if isinstance(a,B):self.l,self.h=a.l,a.h
        else:self.l,self.h=F(a),F(a if b is None else b)
    def __add__(s,o):
        o=B(o);return B(s.l+o.l,s.h+o.h)
    __radd__=__add__
    def __neg__(s):return B(-s.h,-s.l)
    def __sub__(s,o):return s+-B(o)
    def __rsub__(s,o):return B(o)+-s
    def __mul__(s,o):
        o=B(o);ends=[x*y for x in (s.l,s.h) for y in (o.l,o.h)]
        return B(min(ends),max(ends))
    __rmul__=__mul__
    def __truediv__(s,o):
        o=B(o);assert o.h<0 or o.l>0
        return s*B(1/o.h,1/o.l)
    def __rtruediv__(s,o):return B(o)/s

def root(x):
    n=10**16
    def low(t):return F(isqrt(int(t*n*n)),n)
    x=B(x);return B(low(x.l),low(x.h)+F(1,n))

def singular_sum(d):
    d=F(d)
    lo,hi=F(2),F(3)
    for _ in range(65):
        mid=(lo+hi)/2
        a=mid**3-6*mid
        if a<0 or a*a<64*d:lo=mid
        else:hi=mid
    return B(lo,hi)

def poly(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[1]*b[1]+a[0]*b[2]]

def verify():
    r=root(3)
    # Simplest analytic sub-Hesse example. Plus SIC at phases (1,omega,omega^2).
    D=[]; H=[]
    for t in TRIPLES:
        rows=len({i//3 for i in t})
        k=sum(i%3 for i in t)%3
        d=0 if rows==1 else F(3,8) if rows==2 else F(1,2) if k==0 else F(1,8)
        D.append(d)
        s=singular_sum(d);H.append(s*s/3)
    m,e=mass_intervals(D,'one',{})
    agg=sum(h*q for h,q in zip(H,m))
    assert ((agg+9*e-3)/6).h < F(790710,10**6)
    Hesse=(singular_sum(F(3,8))*singular_sum(F(3,8))-3)/6
    assert Hesse.l>F(79312,100000)
    # The explicit rational frame is within 1e-5 of this SIC in projector norm.
    P=frame();dets=[determinant(add(add(P[i],P[j]),P[k])) for i,j,k in TRIPLES]
    eps=F(1,100000)
    for label,p in enumerate(P):
        i,j=(1+label//3)%3,(2+label//3)%3
        z=label%3
        q=[B(0) for _ in range(9)];q[i]=q[j]=B(F(1,2))
        k=3+2*[(0,1),(0,2),(1,2)].index(tuple(sorted((i,j))))
        q[k]=B(F(1,2) if z==0 else F(-1,4))
        q[k+1]=(0 if z==0 else 1 if z==1 else -1)*(-1 if i<j else 1)*r/4
        assert (1-pair(q,p)).h<eps**2
    m,e=mass_intervals(dets,'one',{})
    assert ((sum(h*q for h,q in zip(H,m))+9*eps+9*e-3)/6).h < F(79073,100000)
    # Taylor series of the weighted pure-projector witness along the minus-SIC deformation.
    d=F(3,8);s=singular_sum(d);base=s*s/3
    ds=[];hs=[]
    for t in TRIPLES:
        rows=len({i//3 for i in t});k=sum(i%3 for i in t)%3
        if rows==1 or (rows==3 and k==0):
            ds.append([B(0),B(0),B(0 if rows==1 else F(9,8))]);hs.append([2-base,B(0),B(0)])
            continue
        d1=(3*r/8)*(0 if rows==2 else 1 if k==1 else -1)
        d2=B(0 if rows==2 else F(-9,16))
        a=3*s*s-6
        s1=4*d1/root(d)/a
        s2=(4*d2/root(d)-d1*d1/(d*root(d))-3*s*s1*s1)/a
        ds.append([B(d),d1,d2]);hs.append([B(0),2*s*s1/3,(s1*s1+2*s*s2)/3])
    num=B(0);den=B(0)
    patterns={}
    for part in PARTS:
        i,j,k=part
        signature=tuple(sorted(2 if ds[z][0].l else 1 if ds[z][2].l else 0 for z in part))
        patterns[signature]=patterns.get(signature,0)+1
        w=poly(poly(ds[i],ds[j]),ds[k])
        y=[sum(hs[t][a] for t in part) for a in range(3)]
        num+=poly(w,y)[2];den+=w[0]
    quad=num/(6*den)
    assert patterns=={(2,2,2):168,(1,2,2):81,(0,2,2):27,(1,1,1):3,(0,0,0):1}
    assert base.l>2
    assert F(-11,100)<quad.l<=quad.h<F(-8,100)
    print('  Pure-projector witness: algebraic SIC < 0.790710; Gaussian-rational neighbor < 0.79073.')
    print('  Hesse deformation: scalar witness quadratic coefficient in (-0.11,-0.08).')
