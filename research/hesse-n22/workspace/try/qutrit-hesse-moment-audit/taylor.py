"""Second derivation from 2 by 2 determinants. Independent arithmetic and sign algorithm."""
from math import comb
from fractions import Fraction as F
from functools import lru_cache
if not __debug__: raise RuntimeError("Enable assertions")
S=10**74
class Poly:
    # integer coefficients and an L1 bound on coefficient error, scaled by S
    def __init__(self,C,radius=0):
        self.C=C
        self.r=radius
    def __neg__(a):return Poly({i:-x for i,x in a.C.items()},a.r)
    def __add__(a,b):
        b=aspoly(b)
        D=a.C.copy()
        for i,x in b.C.items():D[i]=D.get(i,0)+x
        return Poly(D,a.r+b.r)
    __radd__=__add__
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return -a+b
    def mag(a):return sum(map(abs,a.C.values()))
    def __mul__(a,b):
        if type(b)==int:return Poly({ij:b*x for ij,x in a.C.items()},abs(b)*a.r)
        b=aspoly(b)
        D={}
        for (i,j),x in a.C.items():
            for (p,q),y in b.C.items():
                k=i+p,j+q
                D[k]=D.get(k,0)+x*y
        r=(a.mag()*b.r+b.mag()*a.r+a.r*b.r)//S+1
        return Poly({i:x//S for i,x in D.items()},r+len(D))
    __rmul__=__mul__
    def __truediv__(a,b):
        if type(b)==int:
            assert b>0
            return Poly({i:x//b for i,x in a.C.items()},len(a.C)+a.r//b+1)
        assert set(b.C)=={(0,0)}
        c=b.C[0,0]
        assert c>b.r
        v=S*S//(c+b.r)
        return a*Poly({(0,0):v},S*S//(c-b.r)+1-v)
    def __pow__(a,n):
        if n==0:return aspoly(1)
        assert n>0
        return a if n==1 else a*(a**(n-1))
    def low(a):return 2*max(a.C.get((0,0),0),0)-a.mag()-a.r
    def high(a):return 2*min(a.C.get((0,0),0),0)+a.mag()+a.r
    def partial(a,ax):
        D={};degree=0
        for (i,j),x in a.C.items():
            k=(i,j)[ax];degree=max(degree,k)
            if k:D[i-1+ax,j-ax]=k*x
        return Poly(D,a.r*degree)
    def half(a,ax,s):
        D={}
        for (i,j),x in a.C.items():
            n=(i,j)[ax]
            for k,t in enumerate(row(n,s)):
                p=(i,k) if ax else (k,j)
                D[p]=D.get(p,0)+((t*x)>>n)
        return Poly(D,a.r+sum((i,j)[ax]+1 for i,j in a.C))
def aspoly(c):
    if type(c)==Poly:return c
    assert type(c) in (int,F)
    return Poly({(0,0):int((c*S)//1)},int(type(c)==F))
@lru_cache(None)
def row(n,s):return tuple(comb(n,k)*s**(n-k) for k in range(n+1))
def root():
    l,h=7*S,8*S
    while h-l>1:
        m=(l+h)//2
        if m**3-12*S*m*m+36*S*S*m>24*S**3:h=m
        else:l=m
    assert l*(l-6*S)**2<24*S**3<h*(h-6*S)**2
    return Poly({(0,0):l},1)
T=root()
X=Poly({(1,0):S});Y=Poly({(0,1):S})
U=6+3*X; g=(U-3)/2
w0=(T-6)/8
x0=(T-6)/3
def remainder(w):
    D=U*w*w
    s=3-g*g+2*U*w-F(3,4)
    R=D*(U-T)+((3*s-T*(T-6)*(D-F(3,8)))/(3*(T-2)))+s*s/25
    return D,s,R
def rebase(P,center,h):
    result=aspoly(0)
    x,y=center
    A=x+X/h;B=y+Y/h
    xx=[aspoly(1)];yy=[aspoly(1)]
    for (i,j),v in P.C.items():
        while i>=len(xx):xx.append(xx[-1]*A)
        while j>=len(yy):yy.append(yy[-1]*B)
        result+=Poly({(0,0):v})*xx[i]*yy[j]
    assert x.mag()+x.r+S//h+1<S and y.mag()+y.r+S//h+1<S
    result.r+=P.r
    return result
def audit(tag,goal,guards,center=None):
    if center:
        dx=goal.partial(0);dy=goal.partial(1)
        H=[dx.partial(0),dy.partial(1),dx.partial(1)]
        h=1<<12
        a,b,c=[rebase(p,center,h) for p in H]
        print("Hessian bounds times 10^6",[(x.low()*10**6//S,-((-x.high()*10**6)//S)) for x in (a,b,c)],flush=True)
        assert a.low()>0 and b.low()>0 and a.low()*b.low()>max(abs(c.low()),abs(c.high()))**2
    stack=[(goal,guards,0,0,0)]
    count=deep=hit=0
    while stack:
        f,G,l,i,j=stack.pop()
        count+=1;deep=max(l,deep)
        if f.low()>=0 or any(q.low()>0 for q in G):continue
        if center:
            def contained(root,idx,depth):
                return (root.high()<<depth)-(idx-1)*S<=((S<<depth)//h) and (idx+1)*S-(root.low()<<depth)<=((S<<depth)//h)
            if contained(center[0],i,(l+1)//2) and contained(center[1],j,l//2):
                hit+=1;continue
        if l>=65 or count>=150000:raise ArithmeticError((tag,l,i,j,count))
        ax=l%2
        G=[q for q in G if q.high()>0]
        for s in (-1,1):
            stack.append((f.half(ax,s),[q.half(ax,s) for q in G],l+1,
                          i if ax else 2*i+s,2*j+s if ax else j))
    print(tag,"boxes",count,"depth",deep,"convex",hit,flush=True)
def bands():
    w=(1+Y)/6
    D,s,R=remainder(w)
    G=[s-F('.017'),-s-F('.017'),3*U*w-g*g]
    audit("band",D*R-F('.0004'),G+[F('.002')-D,D-F('.30')])
    audit("large",D*R+s*s/20-F('.4')*(D-F(3,8))**2,G+[F('.30')-D],(x0,6*w0-1))
def variance():
    z=(1+Y)/18
    w=z*g*g
    D,s,R=remainder(w)
    r=(s+F(3,4))/3
    scale=(1-z*g)**2
    J=((T-3)/2-w0)**2
    a=(w0*w0+3*w0/2+F(3,8))/J
    c=a/4-(3*w0/8+F(3,16))/J
    assert 0<a.low() and a.high()*1000<162*S
    assert -18*S<c.low()*1000 and c.high()<0
    def slot(x,y,o):
        # x,y adjacent, o opposite. Compute trace^2 - 4 det on the plane.
        l=2-x-y
        k=D-1+x+y+o-2*x*y
        tau=x*(1-x)+y*(1-y)+k
        A=(U+1)*z*z*g*g+l*z
        B=(x+y)*U*z*z*g*g+z*tau
        m=A*x-B-c*scale
        n=A*y-B-c*scale
        q=A-a*scale
        trace=m*(1-x)+n*(1-y)+q*k
        det=D*(m*n-x*y*q*q)
        price=D*scale*T/9-(z*g*(g+l+U*w))**2
        return trace**2-4*det+price**2
    def pair(t):
        return (slot(r+t,r+t,r-2*t)+2*slot(r+t,r-2*t,r+t))/3
    p=slot(r,r,r)
    q=pair(1);m=pair(-1);u=pair(2);v=pair(-2)
    assert ((u-v)-8*(q-m)).low()<=0<=((u-v)-8*(q-m)).high()
    # Along t,t,-2t the variance is 2 t^2 and the product is -2 t^3
    odd=(m-q)/4
    quart=(u+v-2*p-4*(q+m-2*p))/96
    lin=(q+m-2*p)/4-2*quart
    goal=scale**2*(F('.023')*s*s/3+F('.18')*R)-p
    guards=[-r,r-1,3*U*z-1,(D+s-F(1,4))**2-4*r**3]
    audit("center",goal,guards,(x0,18*w0/(((T-3)/2)**2)-1))
    audit("convexity",quart,guards)
    for name,N,B,G in [
        ("small",2*r*r,aspoly(1),[r-F('.1')]),
        ("middle",4*r**3-(D+s-F(1,4))**2,2*r,[F('.1')-r,r-F('.5')]),
        ("high",2*(1-r)**2,aspoly(1),[F('.5')-r])]:
        for side,ratio in enumerate([-r/2,(1-r)/2]):
            f=B*B*goal+N*B*(F('.069')*scale*scale-lin-ratio*odd)-N*N*quart
            audit(name+str(side),f,guards+G)
if __name__=="__main__":
    bands()
    variance()
