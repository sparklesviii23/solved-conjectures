"""Exact balanced-basis interpolation for four-ray POVMs."""
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
from fractions import Fraction as F
from math import comb
if not __debug__:
    raise RuntimeError("Enable assertions")

R=65536
N=10**14
class K:
    """An element of Q(sqrt(2))."""
    def __init__(self,a,b=0):
        self.x,self.y=a,b

    def __add__(self,t):
        if isinstance(t,K):
            return K(self.x+t.x,self.y+t.y)
        if isinstance(t,(int,F)):
            return K(self.x+t,self.y)
        return NotImplemented
    __radd__=__add__

    def __neg__(self):
        return K(-self.x,-self.y)

    def __sub__(self,t):
        return self+(-t)

    def __rsub__(self,t):
        return t+(-self)

    def __mul__(self,t):
        if isinstance(t,K):
            return K(self.x*t.x+2*self.y*t.y,self.x*t.y+self.y*t.x)
        if isinstance(t,(int,F)):
            return K(self.x*t,self.y*t)
        return NotImplemented
    __rmul__=__mul__

    def __bool__(self):
        return self.x!=0 or self.y!=0

    def __eq__(self,t):
        return not (self-t)

    def __gt__(self,t):
        z=self-t
        if z.y>=0:
            return z.x>0 or z.x*z.x<2*z.y*z.y
        return z.x>0 and z.x*z.x>2*z.y*z.y

    def __lt__(self,t):
        return (-self)>(-t)


U=K(16,18)
D=49
# Common denominator 6 * D * R^2 * N.
scale=6*D*R**2
pairs=[(0,3),(1,3),(2,3),(3,2)]
tree=[(0,1),(2,1),(2,0),(3,0),(3,2),(1,2),(1,3)]
free=[(i,j) for i in range(4) for j in range(4) if i!=j and (i,j) not in tree]
table={}
with Path(__file__).with_name("direct_rays.txt").open() as fp:
    for line in fp:
        vals=list(map(int,line.split()))
        assert len(vals)==55
        table[tuple(vals[:3]),tuple(vals[3:6])]=[x*scale for x in vals[6:]]


def rays(x,y,z):
    return [(-x,-y,-z),(R,-z,y),(z,R,-x),(-y,x,R)]


def psd(m):
    a,b,c,x,y,z=m
    assert a>0 and a*b>x*x and a*b*c+2*x*y*z>a*z*z+b*y*y+c*x*x


def sub(m,p):
    return tuple(x-y for x,y in zip(m,p))


def eye(t):
    return (t,t,t,0,0,0)


def trace(m):
    return sum(m[:3])


def target(u,v):
    t=(D-U)*2*sum(x*y for x,y in zip(u,v))
    return tuple(N*(3*U*(u[j]*v[k]+u[k]*v[j])+(t if j==k else 0))
                 for j,k in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)))


def total(A):
    return tuple(map(sum,zip(*A)))


@lru_cache(None)
def verify(a,b):
    H=6*D*N*(R**2+sum(x*y for x,y in zip(a,b)))
    B=[target(u,v) for u,v in zip(rays(*a),rays(*b))]
    assert total(B)==eye(H)
    if a[0]==0:
        assert B[0]==eye(0)
        if (a,b) not in table and max(b)>R//4:
            return False
        for m in B[1:]:
            assert trace(m)==H
            psd(m)
        return True
    if (a,b) not in table:
        return False
    data=iter(table[a,b])
    for i,j in pairs:
        C=tuple(next(data) for _ in range(6))
        psd(C)
        t=trace(C)
        B[i]=sub(B[i],C)
        B[j]=sub(B[j],sub(eye(t),C))
        H-=t
    assert H>0
    w=[H-trace(m) for m in B]
    assert sum(w)==H and min(w)>0
    col=[eye(t) for t in w]
    for k,(i,j) in enumerate(free+tree):
        if k<len(free):
            x,y,d,e,f=[next(data) for _ in range(5)]
            m=(x,y,w[j]-x-y,d,e,f)
        elif (k-len(free))%2==0:
            m=B[i]
        else:
            m=col[j]
        psd(m)
        assert trace(m)==w[j]
        B[i]=sub(B[i],m)
        col[j]=sub(col[j],m)
    assert all(m==eye(0) for m in B+col)
    assert list(data)==[]
    return True


def dist(edge):
    return sum((x-y)**2 for x,y in zip(*edge))


def cover(simplex,depth=0):
    if all((R-t[1]+t[2])*16<=R for t in simplex):return 1
    edges=list(combinations_with_replacement(sorted(simplex),2))
    if all(verify(*e) for e in edges):
        return 1
    assert depth<50
    a,b=max((e for e in edges if e[0][0]>0 or max(t[0] for t in simplex)>R//4),key=dist)
    c=tuple((x+y)//2 for x,y in zip(a,b))
    assert a!=b and all(x+y==2*z for x,y,z in zip(a,b,c))
    return sum(cover(tuple(c if x==z else x for x in simplex),depth+1) for z in [a,b])


class Poly(dict):
    # Sparse polynomials in three variables over K.
    def __init__(self,t):
        if isinstance(t,dict):
            super().__init__((k,x) for k,x in t.items() if x)
        else:
            super().__init__({(0,0,0):t} if t else {})

    def __neg__(self):
        return Poly({k:-x for k,x in self.items()})

    def __add__(self,p):
        g=dict(self)
        for k,x in Poly(p).items():
            g[k]=g.get(k,0)+x
        return Poly(g)
    __radd__=__add__

    def __sub__(self,p):
        return self+(-p)

    def __rsub__(self,p):
        return p+(-self)

    def __mul__(self,p):
        g={}
        for i,x in self.items():
            for j,y in Poly(p).items():
                k=tuple(a+b for a,b in zip(i,j))
                g[k]=g.get(k,0)+x*y
        return Poly(g)
    __rmul__=__mul__


def positive(p,order,n=8):
    # Homogeneous barycentric positivity, after factoring (u+v+w)^order.
    assert min(map(sum,p))>=order
    d=max(map(sum,p))
    assert d<=n
    for i in range(n+1):
        for j in range(n-i+1):
            t=(i,j,n-i-j)
            rows=[0]*(d-order+1)
            for e,c in p.items():
                k=sum(e)
                if all(h<=l for h,l in zip(e,t)):
                    b=1
                    for a in range(k):
                        b*=n-a
                    a=1
                    for g,h in zip(e,t):
                        for l in range(g):
                            a*=h-l
                    rows[k-order]+=c*F(a,b*16**(k-order))
            for k in range(d-order+1):
                z=sum(rows[l]*F(comb(k,l),comb(d-order,l)) for l in range(k+1))
                assert z>0


def patch():
    def add(a,b):
        return tuple(x+y for x,y in zip(a,b))
    def mul(t,v):
        return tuple(t*x for x in v)
    def sq(p):
        a,b,c=p
        return (a*a,b*b,c*c,a*b,a*c,b*c)
    u,v,w=[Poly({tuple(int(i==j) for j in range(3)):1}) for i in range(3)]
    x,y,z=-u,-u-v,w
    h=[Poly(1),1+x,1+y,z]
    ray=[(-1-x,-1-y,-z),(1,-z,1+y),(z,1,-1-x),(-1-y,1+x,1)]
    center=[(-1,-1,0),(1,0,1),(0,1,-1),(-1,1,1)]
    V=U*F(1,D)
    t=(1-V)*F(2,3)
    g=K(F(1,7),F(2,7))
    Fc=mul(F(1,3),sq(center[3]))
    B=[]
    for r in ray:
        p=sq(r)
        B.append(add(mul(V,p),eye(t*F(1,2)*trace(p))))
    data=iter(K(F(a),F(b)) for a,b in (s.split() for s in Path(__file__).with_name("direct_patch.txt").read_text().splitlines()))
    variables=[x,y,z,x*x,x*y,x*z,y*y,y*z,z*z]
    delta=[0]*15
    for item in variables:
        for i in range(15):
            delta[i]+=next(data)*item
    assert list(data)==[]
    M={}
    for i in range(3):
        k,l=(i+1)%3,(i+2)%3
        M[i,3]=mul(z*z*F(1,3),add(sq(center[i]),Fc))
        f=add(mul(-3*g,center[k]),sub(center[i],center[l]))
        start=add(mul(F(1,12),sq(f)),mul(t*F(1,2),Fc))
        a,b,c,d,e=delta[5*i:5*i+5]
        M[i,k]=add(start,(a,b,h[k]*h[k]-1-a-b,c,d,e))
        M[i,l]=sub(sub(B[i],M[i,3]),M[i,k])
    for k in range(3):
        M[3,k]=sub(eye(h[k]*h[k]),total([M[(k+1)%3,k],M[(k+2)%3,k]]))
    for k in range(4):
        assert not any(sub(total([M[i,k] for i in range(4) if i!=k]),eye(h[k]*h[k])))
        assert not any(sub(total([M[k,i] for i in range(4) if i!=k]),B[k]))
    for (i,k),m in M.items():
        assert trace(m)==h[k]*h[k]
        if k==3:
            continue
        a,b,c,d,e,f=m
        positive(a*b+b*c+c*a-d*d-e*e-f*f,0)
        positive(a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d,2)
    print("Sharp trine patch passed.")


if __name__=="__main__":
    root=((0,0,0),(R,0,0),(R,R,0),(R,R,R))
    leaves=cover(root)
    print("Direct simulation passed on",leaves,"tetrahedra")
    patch()
