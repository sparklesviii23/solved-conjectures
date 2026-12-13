"""Exact price and weight counterexamples to a prescribed first label."""
from fractions import Fraction as Q
import json
from pathlib import Path
assert __debug__
lo,hi=Q(6895719,10**8),Q(6895720,10**8)
def p(z):
    T=3+6*(1-3*z)
    assert T>6
    return T*(T-6)**2-24
assert p(lo)>0>p(hi)
# p,q, a,u,m,n,t,w,c,b in units 10^-4
cases=[
 (2,3,4850,5002,1590,8410,570,1650,1350,7130),
 (2,3,4300,5001,850,9150,608,1830,2162,6008),
 (3,4,4300,3340,2100,7900,950,1050,1980,7410),
]
# A complex 3x3 symmetric/Hermitian entry convention. The only possible imaginary
# part occurs in position 01 or 02 and is in units sqrt(d). There is no 12
# off-diagonal in a cost. In a real dual, 12 may be nonzero.
def rays(case):
    p,q,*nums=case
    a,u,m,n,t,w,c,b=map(lambda z:Q(z,10000),nums)
    v=(3-a-p*u)/q
    x=1-1/(p*u)
    y=1-1/(q*v)
    assert 0<min(x,y,a,u,v) and max(x,y,a,u,v)<1 and min(m,n,t,w,c,b)>0
    assert (a+p*u*x+q*v*y,p*u*(1-x),q*v*(1-y))==(1,1,1)
    return a,u,v,x,y,m,n,t,w,c,b
# Representatives: 0 apex, 1 first circle, 2 second circle. Each pair J
# defines all binary tests in both orders and the ternary test with the apex
# when 0 is absent. d is 3 for trine pairs and 1 otherwise.
def systems(case):
    p,q=case[:2]
    a,u,v,x,y,m,n,t,w,c,b=rays(case)
    for i,j,z in [(0,1,0),(0,2,0),(1,2,0),(1,1,p),(2,2,q)]+([(2,2,2)]if q==4 else []):
        d=3 if z==3 else 1
        e=2 if z==4 else 1
        D=(Q(1),(1-x)/x,(1-y)/y*e)
        def C(k,sg):
            # Real and imaginary parts of the phase, including scale sqrt(e)
            r,l=[(1,0),(0,sg),(Q(1,2),sg*Q(1,2)),(1,sg)][(0,2,3,4).index(z)]
            if k==0:A=(0,m,n);B=(0,)*5
            if k==1:A=(t*(1-x),t*x,w);B=(-r*t*(1-x),0,0,l*t*(1-x),0)
            if k==2:A=(b*(1-y),c,b*y);B=(0,-r*b*(1-y),0,0,l*b*(1-y))
            return tuple(D[h]*(A[h]-hi*sum(A))for h in range(3))+B,sum(A)
        yield (i,j,z),D,d,C(0,0),C(i,1),C(j,-1)
def minus(U,V,L,D):
    return tuple(a-b-(L*D[j] if j<3 else 0)for j,(a,b)in enumerate(zip(U,V,strict=True)))
def check(A,d):
    a,b,c,x,y,z,u,v=A
    h=x*x+d*u*u
    det=a*b*c-c*h-a*z*z-b*(y*y+d*v*v)+2*z*(x*y+d*u*v)
    assert min(a,a*b-h,det)>0
def verify(idx,case,duals):
    p,q=case[:2]
    a,u,v,x,y,m,n,t,w,c,b=rays(case)
    assert 0<m<n and 0<t<w and 0<c<b
    scores=[(a,m,n),(u,t,w),(v,c,b)]
    for h,l,r in scores[1:]:
        assert (n-m)*(r+l)>(r-l)*(n+m)
        if idx==0:
            assert h>a and h**4*l<a**4*m and h**4*r<a**4*n
        if idx==1:assert n-m==Q(83,100) and (r+l)<(n+m) and r<n
        if idx==2:assert h<a and l<m and r<n
    eps=Q(1,2000)
    assert min((l+r)*(1-3*hi)for h,l,r in scores)>eps
    vals=[]
    for (i,j,z),D,d,(anchor,_),(A,s),(B,r) in systems(case):
        for L,U,g in [(A,B,r),(B,A,s)]:
            check(minus(L,U,eps-(1-3*hi)*g,D),d)
        if i==0:continue
        Y,h=duals[len(vals)]
        assert len(Y)==len(h)==3 and Y==[list(t)for t in zip(*Y)]
        assert all(type(u)==int for row in Y+[h]for u in row)
        G=Q(1,10**10)
        R=tuple(G*Y[f][g]for f,g in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)])+(0,0)
        val=sum(G*Y[f][f]/D[f]for f in range(3))+sum(h)*G
        assert val>eps
        for L,g in zip((anchor,A,B),h):check(minus(L,R,g*G,D),d)
        vals.append(val)
    assert len(duals)==len(vals)
    # Unrestricted basis: e1 plus two directions in the 02 plane matched
    # to the most separated phase pair on the second circle.
    top=t*x+b-lo*(t+w+2*(c+b))+eps
    assert top>0 and top*top<b*b*q*y*(1-y)
    print("case",idx+1,"weights",a,u,v,"squared components",x,y,"ternary lower bounds in 1e-8 units",*[z*10**8//1 for z in vals])
def heavy():
    a,u=Q(613,1000),Q(4612,10**4)
    v=(3-a-2*u)/3
    for p,s,t in [(u,243251,859552),(v,16223,991808)]:
        assert a>p and s<t and a**4*354189>p**4*s and a**4*416112>p**4*t
if __name__=="__main__":
    data=json.loads(Path(__file__).with_name("duals.json").read_text())
    for i,(case,duals) in enumerate(zip(cases,data,strict=True)):verify(i,case,duals)
    heavy()
    print("PASS shifted losses exceed 1/2000 for all restricted assignments in cases 1-3.")
    print("PASS unrestricted assignment below -1/2000 in each. PASS power comparisons for archived heavy example.")
