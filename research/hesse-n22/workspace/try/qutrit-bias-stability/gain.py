"""Strengthened simultaneous qutrit amplitude bound. All proof decisions use integers or fractions."""
from fractions import Fraction as F
from itertools import product, permutations
from functools import lru_cache
from math import comb, isqrt, factorial
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def bracket():
    def p(t): return t*(t-6)**2 - 24
    a,b=F(31,4),F(194,25)
    for _ in range(75):
        c=(a+b)/2
        if p(c)<0: a=c
        else: b=c
    assert p(a)<0<p(b) and a>6
    return a,b

TL,TH=bracket()
CL,CH=(TL-6)/8,(TH-6)/8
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
H0=Q,Q,Q,F(0)
H1=Q,Q,Q,F(3,8)
H2=Q,Q,F(1),F(0)
H3=F(1),F(1),F(1),F(0)
# Each feature vector below gives one square, divided by 10000^2.
ROWS=((75,-36423,-52327),(-9544,99543),(3766,63462),
      (-4488,-80428,2485),(-5300,45742,86153),(-7056,51088,52785))
FITTED=[0,0,0,0,183302,-153833,-204190,202850,0,10,7894]
UNKNOWN=(0,1,2,3,8)

def feature(k,y,j):
    h=y-Q
    w=ROWS[k]
    if not k:return (j-F(1,9))*w[0]+(w[1]+w[2]*h)*h*(y-1)
    if k<=2:return h*(w[0]+h*w[1])
    return w[0]+h*(w[1]+h*w[2])

@lru_cache(None)
def terms(ind):
    p=[X,Y,Z]
    s=sum(p)
    r=(D+s-1)/2
    v=[s/3-F(1,3)]
    for h in range(4):
        v.append(sum((x-Q)**h*(D-(1-x)/3) for x in p)/3)
        if h:v.append(sum((x-Q)**h*(s-x-F(2,3)) for x in p)/3)
    collision=F(sum(ind),3)
    v.extend([collision*(s/3-F(5,9)),sum(x*x for x in p)/3-F(1,6),Poly(collision-F(1,9))])
    assert len(v)==len(FITTED)
    code=sum(w*F(c,10000) for w,c in zip(v,FITTED))
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        y,z=p[j],p[k]
        t=r-y*z
        u=(1-y)*(1-z)-D
        harmonics=(Poly(1),t,u-D,2*t*t-y*z*u,t*(u-2*D),u*u-4*u*D+D*D)
        for a,b in enumerate(harmonics):
            code+=b*feature(a,y,ind[j])*feature(a,z,ind[k])/300000000
    return [v[i] for i in UNKNOWN]+[code]

DISTINCT=(0,0,0)
DOUBLE=(0,0,1)
TRIPLE=(1,1,1)
def construct(c):
    w=terms(DISTINCT);r=terms(DOUBLE)
    system=[[v.at(*p) for v in rows] for p,rows in ((H0,w),(H1,w),(H2,r))]
    system.append([(v.grad(0)+c*v.grad(3)).at(*H1) for v in w])
    system.append([(v.grad(0)+v.grad(1)).at(*H2) for v in r])
    for i in range(5):
        row=next(k for k in range(i,5) if system[k][i])
        system[i],system[row]=system[row],system[i]
        t=system[i][i]
        system[i]=[x/t for x in system[i]]
        for j in range(5):
            if j!=i:
                system[j]=[x-system[j][i]*y for x,y in zip(system[j],system[i])]
    coeff=[-line[-1] for line in system]+[1]
    def get(ind):return sum(val*p for val,p in zip(coeff,terms(ind)))
    W=get(DISTINCT)
    A=get(DOUBLE).subst(X,X,1,0)
    assert W.at(*H0)==W.at(*H1)==A.at(*H2)==get(TRIPLE).at(*H3)==0
    assert W.grad(0).at(*H1)+c*W.grad(3).at(*H1)==A.grad(0).at(*H2)==0
    assert all(W.subst(x,y,z,D)==W for x,y,z in permutations((X,Y,Z)))
    return W,A

WL,AL=construct(CL)
WH,AH=construct(CH)
CREDIT=F(1,4)
extra=CREDIT*((X-Q)**2+(Y-Q)**2+(Z-Q)**2)/3
WL+=extra
WH+=extra
AL+=CREDIT*2*(X-Q)**2/3
AH+=CREDIT*2*(X-Q)**2/3
assert WL.grad(3).at(*H1)==WH.grad(3).at(*H1)>0
assert all(l<=2 and max(i,j,k)+l<=4 for i,j,k,l in set(WL)|set(WH))

if __name__=='__main__':
    print("moment polynomial and equality conditions verified")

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

def doubles():
    for A in [AL,AH]:
        P=A.subst(X+Q,0,0,0)
        assert all(i>=2 for i,j,k,l in P)
        quotient=Poly({(i-2,0,0,0):v for (i,j,k,l),v in P.items()}).subst(X-Q,0,0,0)
        assert A==(X-Q)**2*quotient
        simple_bernstein(quotient)

RADIUS=F(1,64)
KAPPA=F(9,20)
def arithmetic():
    d=RADIUS
    a=Q-d;b=Q+d
    u=2*TH*CH
    cmin=2-u/3-d
    cmax=2-2*TL*CL/3+d
    assert cmin>2*b
    def bound(e,r):
        return cmin/2-(9-TL)/6-(cmax-2*a)*r-b*e/12-4*d/3*(1+e/12)
    var=8*d*d/3
    assert bound(F(3,2),F(1,12))>F(1,8)
    assert F(4,9)*var<F(1,8)**2/32
    assert F(2,3)/32/36<F(1,40)**2
    assert bound(F(1,32),F(1,40))>F(9,50)
    k=F(16,25)
    assert 1/(9*F(9,50)*(1-F(2,3)/32))<k
    assert (6*(u+3*d)*k+9*var*k*k)/(4*TL)<KAPPA
    assert 1/(4*TL)<KAPPA/3

def local():
    # The fourth variable below interpolates between the rational endpoints for c.
    h=X+Y+Z;e=X*X+Y*Y+Z*Z
    c=CL+D*(CH-CL)
    def shifted(U):
        def at(w):return w.subst(Q+X,Q+Y,Q+Z,U)
        return at(WL)*(1-D)+at(WH)*D
    def bound(t,side):
        assert all(i+j+k for i,j,k,l in t)
        def pick(i,j):
            return sum((D**l*v for (a,b,f,l),v in t.items() if (a,b,f)==(i,j,0)),Poly())
        linear=pick(1,0);b=pick(1,1)/2;a=pick(2,0)-b
        remainder=t-linear*h-a*e-b*h*h
        assert all(i+j+k>2 for i,j,k,l in remainder)
        def sup(poly):return poly.get(ZERO,0)+sum(max(v,0) for z,v in poly.items() if z!=ZERO)
        if side==0:
            assert not linear and sup(b)<0
        else:
            assert sup(side*linear)+3*RADIUS*max(0,sup(b))<0
        # The ungrouped sum of the coefficient magnitudes already suffices.
        error=sum(abs(v)*RADIUS**(i+j+k-2) for (i,j,k,l),v in remainder.items())
        if side==0:
            # For a symmetric polynomial, average the three rotations of each monomial.
            assert all(remainder.subst(*perm,D)==remainder for perm in [(Y,Z,X),(Z,X,Y)])
            error/=3
        assert sup(a)+error<0
    bound(shifted(0),1)
    bound(shifted(-h),-1)
    bound(shifted(F(3,8)+c*h+KAPPA*e),0)
    for w in [WL,WH]:
        A=w.grad(3).grad(3).subst(X+Q,Y+Q,Z+Q,0)
        assert A[ZERO]>sum(abs(v)*RADIUS**sum(k) for k,v in A.items() if k!=ZERO)

if __name__=='__main__':
    doubles()
    arithmetic()
    local()
    print("double labels, weight bounds and local polynomial verified")

# Triple of weights is a_i=(1-v_i)/2 with nonnegative v summing to one.
# 16 times the weight test has homogeneous degree four on this simplex.
# Its Bernstein coefficients take the form A_i(x) - sqrt(D) B_i.
SCALE=1<<36
ALOW=(9-TH)/18
AHIGH=(9-TL)/18
QLOW=F(isqrt(TL.numerator*SCALE*SCALE//(TL.denominator*9)),SCALE)
assert QLOW>F(9,10) and 9*QLOW**2<=TL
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
        if all(x>=SCALE//4-SCALE//64 and x+w<=SCALE//4+SCALE//64 for x in pt):
            cnt['local']+=1
            return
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
    print("PASS")
