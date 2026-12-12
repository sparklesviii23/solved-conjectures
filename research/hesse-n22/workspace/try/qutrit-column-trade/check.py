"""Exact amplitude bound from collision probability. All proof decisions are rational."""
import json,sys
from fractions import Fraction as F
from itertools import product, permutations
from functools import lru_cache
from math import comb,isqrt,factorial
from collections import Counter
if not __debug__:raise RuntimeError('Assertions required')
def parameters(path):
    with open(path) as f:v,h,z,M=json.load(f)
    v=F(v);h=F(h)
    assert F(79313,100000)<=v<=F(7,8) and F(1,9)<h<=F(1,5)
    assert len(z)==11 and all(type(j)==int for j in z)
    assert z[9]>=0 and z[10]==10**6 and len(M)==6
    for j,m in enumerate(M):
        sizes=[(3,4),(2,),(2,),(3,),(3,),(3,)]
        assert all(len(r) in sizes[j] for r in m)
        assert all(type(y)==int for r in m for y in r)
    return v,h,[F(j,10**6) for j in z],M
v,minimum,z,M=parameters(sys.argv[1])
print('amplitude squared',(1+2*v)/3,'collision probability >=',minimum)
ZERO=(0,0,0,0)


class Poly(dict):
    def __init__(self,x=0):
        if isinstance(x,dict):super().__init__((k,v) for k,v in x.items() if v)
        else:super().__init__({ZERO:F(x)} if x else {})
    def __add__(self,q):
        z=dict(self)
        for k,w in Poly(q).items():z[k]=z.get(k,0)+w
        return Poly(z)
    __radd__=__add__
    def __neg__(self):return self*(-1)
    def __sub__(self,q):return self+(-q)
    def __rsub__(self,q):return -self+q
    def __mul__(self,q):
        if not isinstance(q,Poly):return Poly({k:v*q for k,v in self.items()})
        z={}
        for i,v in self.items():
            for j,w in q.items():
                k=tuple(a+b for a,b in zip(i,j))
                z[k]=z.get(k,0)+v*w
        return Poly(z)
    __rmul__=__mul__
    def __truediv__(self,q):return self*F(1,q)
    def __pow__(self,p):
        assert isinstance(p,int) and p>=0
        z=Poly(1)
        for _ in range(p):z=z*self
        return z
    def subst(self,x,y,z,d):
        a,b,c,t=({i:v**i for i in set(e[j] for e in self)} for j,v in enumerate((x,y,z,d)))
        return sum((w*a[i]*b[j]*c[k]*t[l] for (i,j,k,l),w in self.items()),Poly())
    def grad(self,j):
        return Poly({tuple(a-(i==j) for i,a in enumerate(e)):v*e[j] for e,v in self.items() if e[j]})
    def at(self,x,y,z,d):
        return sum(w*x**i*y**j*z**k*d**l for (i,j,k,l),w in self.items())
    def deg(self):return tuple(max(e[j] for e in self) for j in range(4))

X,Y,Z,D=(Poly({tuple(int(i==j) for i in range(4)):F(1)}) for j in range(4))
Q=F(1,4)
def simple_bernstein(p):
    # One variable in [0,1], strict negativity.
    n=p.deg()[0]
    assert p.deg()[1:]==(0,0,0)
    coeff=[sum(v*F(comb(j,k[0]),comb(n,k[0])) for k,v in p.items()) for j in range(n+1)]
    def prove(c,d):
        if max(c)<0:return
        assert d<24
        l=[];r=[]
        while c:
            l.append(c[0]);r.append(c[-1])
            c=[(x+y)/2 for x,y in zip(c,c[1:])]
        prove(l,d+1);prove(r[::-1],d+1)
    prove(coeff,0)

def columns(ind):
    p=[X,Y,Z];S=X+Y+Z;r=(D+S-1)/2
    W=[S/3-F(1,3)]
    for h in range(4):
        W.append(sum((x-Q)**h*(D-(1-x)/3) for x in p)/3)
        if h:W.append(sum((x-Q)**h*(S-x-F(2,3)) for x in p)/3)
    J=F(sum(ind),3)
    W.extend([J*(S/3-F(5,9)),sum(x*x for x in p)/3-F(1,6),Poly(J-minimum)])
    A=sum(a*g for a,g in zip(z,W))
    def radial(row,y,j,k):
        f=([j,y*y,y*y*y,Poly(1)] if k==0 else ([y,y*y] if k in (1,2) else [Poly(1),y,y*y]))
        return sum(t*h for t,h in zip(row,f))
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        y,w=p[j],p[k]
        t=r-y*w;u=(1-y)*(1-w)-D
        harmonics=(Poly(1),t,u-D,2*t*t-y*w*u,t*(u-2*D),u*u-4*u*D+D*D)
        for l,g in enumerate(harmonics):
            for row in M[l]:
                A+=g*radial(row,y,ind[j],l)*radial(row,w,ind[k],l)/(3*10**12)
    return A
WL=WH=columns((0,0,0))
assert all(WL.subst(x,y,z0,D)==WL for x,y,z0 in permutations((X,Y,Z)))
assert all(l<=2 and max(i,j,k)+l<=4 for i,j,k,l in WL)
assert columns((1,1,1)).at(1,1,1,0)<0
simple_bernstein(columns((0,0,1)).subst(X,X,1,0))
print('pair and triple collision bounds verified')
SCALE=1<<36
ALOW=AHIGH=(1-v)/3
QLOW=F(isqrt((1+2*v)*SCALE*SCALE//3),SCALE)
assert QLOW>F(9,10) and 3*QLOW**2<=1+2*v

SIMP=tuple((a,b,4-a-b) for a in range(5) for b in range(5-a))
VERTICES=[i for i,j in enumerate(SIMP) if max(j)==4]
def simplex_data():
    s=X+Y+Z;u=[s-X,s-Y,s-Z]
    pairs=[u[(i+1)%3]*u[(i+2)%3] for i in range(3)]
    p=u[0]*u[1]*u[2]*s
    block=[16*AHIGH**2*s**4-8*ALOW*sum(pairs)*s*s+4*p]+[g*g for g in pairs]+[4*QLOW*p]
    assert all(sum(k)==4 and k[3]==0 for g in block for k in g)
    def value(g,e):
        a,b,c=e
        return g.get((*e,0),0)*factorial(a)*factorial(b)*factorial(c)
    from math import lcm
    m=lcm(*(v.denominator for g in block for v in g.values()))
    data=[tuple(int(value(g,e)*m) for g in block) for e in SIMP]
    assert all(row[-1]>=0 for row in data)
    assert [i for i,z in enumerate(data) if z[-1]==0]==VERTICES
    return data

def children():
    # For each child vertex, an unnormalized barycentric sum of two parent vertices.
    faces=[((0,0),(0,1),(0,2)),((1,1),(1,0),(1,2)),
           ((2,2),(2,0),(2,1)),((0,1),(1,2),(0,2))]
    for f in faces:
        matrix=[]
        for t in SIMP:
            rows=[pair for i,pair in enumerate(f) for j in range(t[i])]
            counts=Counter(SIMP.index(tuple(w.count(i) for i in range(3))) for w in product(*rows))
            assert sum(counts.values())==16
            matrix.append(tuple(counts.items()))
        yield matrix

TRIANGLE=simplex_data()
CHILDREN=list(children())
def prolong(values,mat):
    return [sum(c*values[j] for j,c in row) for row in mat]

def ceildiv(n,d):
    assert d>0
    return -((-n)//d)

@lru_cache(None)
def contact_limit(pt):
    # pt is in units of 1/SCALE. The result is a rounded-up bound for D*SCALE.
    from heapq import heappush,heappop
    x,y,z=sorted(pt)
    a=[m*SCALE+i*x+j*y+k*z for m,i,j,k,b in TRIANGLE]
    b=[r[-1]*SCALE for r in TRIANGLE]
    if any(a[j]>=0 for j in VERTICES):return None
    depth=0
    best=0
    todo=[]
    def add(a,b):
        nonlocal best
        if max(a)<0:return
        assert all(t>0 or t==0 and s<0 for s,t in zip(a,b))
        hi=max(ceildiv(s*SCALE,t) for s,t in zip(a,b) if s>=0)
        for j in VERTICES:
            if a[j]>0:best=max(best,a[j]*SCALE//b[j])
        heappush(todo,(-hi,a,b))
    add(a,b)
    # The numerical cutoffs only control sharpness, never validity.
    while todo and -todo[0][0]>best+SCALE//20000 and depth<50:
        _,a,b=heappop(todo)
        for m in CHILDREN:
            add(prolong(a,m),prolong(b,m))
        depth+=1
    if not todo:return 0
    return ceildiv(todo[0][0]**2,SCALE)

# Tensor Bernstein coefficients in the squared overlaps, degree four per variable.
GRID=tuple(product(range(5),repeat=3))
CORNERS=tuple(product(range(2),repeat=3))

def global_coefficients():
    def convert(w):
        result=[]
        for i,j,k in GRID:
            coeff=[F(0)]*3
            for (p,q,r,l),v in w.items():
                if p<=i and q<=j and r<=k:
                    coeff[l]+=v*F(comb(i,p)*comb(j,q)*comb(k,r),comb(4,p)*comb(4,q)*comb(4,r))
            result.append(tuple(ceildiv(z.numerator*SCALE,z.denominator) for z in coeff))
        return result
    return [tuple(map(max,zip(a,b))) for a,b in zip(convert(WL),convert(WH))]

def cuts(n):
    rows=[]
    for j in range(0,125,n*5):
        for i in range(j,j+n):
            rows.append(tuple(range(i,i+5*n,n)))
    return rows

CUTS=tuple(cuts(s) for s in (25,5,1))
def half(matrix,axis,side):
    output=[None]*125
    for row in CUTS[axis]:
        for t in range(3):
            a,b,c,d,e=(matrix[i][t] for i in (row if side==0 else row[::-1]))
            data=(a,(a+b+1)//2,(a+2*b+c+3)//4,(a+3*(b+c)+d+7)//8,
                  (a+4*b+6*c+4*d+e+15)//16)
            for i,v in zip(row if side==0 else row[::-1],data):
                if not t:output[i]=[v]
                else:output[i].append(v)
    return output

def goodquad(coeff,lo,hi):
    s=SCALE
    for c,b,a in coeff:
        u=b*s;v=c*s*s
        if (a*lo+u)*lo+v>=0 or (a*hi+u)*hi+v>=0:return False
        if a<0 and 2*a*lo>-u>2*a*hi and 4*a*v<=u*u:return False
    return True

ELEVATE=[[(index,(i if a else 4-i)*(j if b else 4-j)*(k if c else 4-k))
          for index,(a,b,c) in enumerate(CORNERS) if (i if a else 4-i)*(j if b else 4-j)*(k if c else 4-k)]
         for i,j,k in GRID]
def elev(corners,sign):
    return [sign*ceildiv(sign*sum(c*corners[j] for j,c in row),64) for row in ELEVATE]

def multiplier(coeff,lo,hi,limit,sign):
    # Find a common nonnegative multiplier by intersecting open half-lines.
    # This proves negativity after adding multiplier * sign * (limit - D).
    L,t=0,1;H,r=1,0
    s=SCALE
    for (c,b,a),u in zip(coeff,limit):
        for p,q in ((lo,lo),(lo,hi),(hi,hi)):
            y=2*a*p*q+b*(p+q)*s+2*c*s*s
            x=sign*(2*u-p-q)
            if x>0:
                if y>=0:return False
                if -y*r<H*x:H,r=-y,x
            elif x<0:
                if y*t>L*(-x):L,t=y,-x
            elif y>=0:return False
            if L*r>=H*t:return False
    return True

def split_d(coeff,lo,hi,limits,steps):
    if goodquad(coeff,lo,hi):return True
    if any(multiplier(coeff,lo,hi,u,sign) for u,sign in limits):return True
    if not steps or hi-lo<2:return False
    mid=(hi+lo)//2
    return split_d(coeff,lo,mid,limits,steps-1) and split_d(coeff,mid,hi,limits,steps-1)

def check_cell(pt,w,coeff):
    s=SCALE
    points=[tuple(x+i*w for x,i in zip(pt,key)) for key in CORNERS]
    x,y,z=(j+w//2 for j in pt)
    r=max(1,isqrt(x*y*z//s))
    up=[];down=[]
    for x,y,z in points:
        radius=r+ceildiv(x*y*z,s*r)
        up.append(s-x-y-z+radius)
        down.append(s-x-y-z-radius)
    lo=max(0,min(down));hi=min(s-max(pt),max(up))
    if hi<lo:return 'outside'
    if goodquad(coeff,lo,hi):return 'direct'
    limits=[(elev(up,1),1),(elev(down,-1),-1)]
    if split_d(coeff,lo,hi,limits,2):return 'gram'
    Fmax=contact_limit(tuple(sorted(points[-1])))
    if Fmax is None:return
    hi=min(hi,Fmax)
    if hi<lo or goodquad(coeff,lo,hi):return 'simplex'
    data=[contact_limit(tuple(sorted(a))) for a in points]
    if None in data:return
    limits.insert(0,(elev(data,1),1))
    if split_d(coeff,lo,hi,limits,3):return 'envelope'

def check_global():
    cnt=Counter()
    def visit(pt,w,coeff,level):
        cnt['visited']+=1
        cnt['depth']=max(cnt['depth'],level)
        why=check_cell(pt,w,coeff)
        if why:cnt[why]+=1;return
        if level>=20:
            raise AssertionError(('unproved cell',pt,w,level))
        h=w//2
        for i in range(2):
            x=pt[0]+i*h
            a=half(coeff,0,i)
            for j in range(2):
                y=pt[1]+j*h
                if x>y:continue
                b=half(a,1,j)
                for k in range(2):
                    z=pt[2]+k*h
                    if y>z:continue
                    visit((x,y,z),h,half(b,2,k),level+1)
    visit((0,0,0),SCALE,global_coefficients(),0)
    print("global cells",sorted(cnt.items()))
    print("distinct simplex corners",contact_limit.cache_info().currsize)

if __name__=='__main__':
    check_global()
    print('PASS',v,minimum)
