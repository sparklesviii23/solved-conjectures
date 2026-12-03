"""Exact volume-polar certificates. Python standard library only."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter
from math import comb, lcm, prod, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def add(*terms):
    out=Counter()
    for p in terms:out.update(p)
    return dict(out)

def scale(p,a):return {k:v*a for k,v in p.items()}

def times(p,q):
    out=Counter()
    for i,v in p.items():
        for j,w in q.items():out[tuple(a+b for a,b in zip(i,j))]+=v*w
    return dict(out)

def multiply(ps,dim):
    p={(0,)*dim:1}
    for z in ps:p=times(p,z)
    return p

def elementary(ps,k,dim):
    return add(*(multiply(sub,dim) for sub in combinations(ps,k)))

def spectral_minorant(d,a,b,k,c):
    # Coefficients in units of one million. Sort the singular values and
    # normalize the largest to 1. The others are products of successive ratios.
    dim=d-1
    X=[{tuple(int(j>=i) for j in range(dim)):1} for i in range(d)]
    X2=[times(x,x) for x in X]
    R=add(*X2); S=add(*X)
    D=multiply(X2,dim)
    coeff=add(scale(times(D,add(scale(times(S,S),10**6),scale(R,-a))),d**d),
              scale(multiply([elementary(X2,d-1,dim),R,R],dim),-b*d**(d-1)),
              scale(multiply([elementary(X2,d-2,dim),R,R,R],dim),-k*d**(d-2)),
              scale(multiply([R]*(d+1),dim),c))
    # Monomial to tensor Bernstein. Use the same positive denominator
    # for every control and round subsequent de Casteljau splits downward.
    deg=2*(d+1);base=deg+1;tensor=list(product(range(base),repeat=dim))
    den=lcm(*(comb(deg,i) for i in range(base)))
    assert all(max(key)<=deg for key in coeff)
    controls=[coeff.get(key,0) for key in tensor]
    paths=[]
    for j in range(dim):
        stride=base**(dim-1-j)
        lines=[[start+h*stride for h in range(base)] for start,key in enumerate(tensor) if key[j]==0]
        paths.append(lines)
        for line in lines:
            row=[controls[i] for i in line]
            for h,i in enumerate(line):
                controls[i]=sum(row[l]*comb(h,l)*(den//comb(deg,l)) for l in range(h+1))
    stack=[(controls,0)];accepted=0
    while stack:
        net,depth=stack.pop()
        if min(net)>=0:
            accepted+=1
            continue
        assert depth<65 and max(net)>0,(d,depth)
        left=[0]*len(net);right=left.copy()
        for line in paths[depth%dim]:
            row=[net[i] for i in line]
            for i,j in zip(line,reversed(line)):
                left[i],right[j]=row[0],row[-1]
                row=[(a+b)//2 for a,b in zip(row,row[1:])]
        stack.extend(((left,depth+1),(right,depth+1)))
    return accepted

def moment_proof(d,coef):
    leaves=spectral_minorant(d,*coef)
    a,b,k,c=[Q(t,10**6) for t in coef]
    if d==3:
        assert k==0 and c*Q(17,18)>2*b
        score=a+7*b-Q(28,9)*c
    else:
        # Per-unit variance lower bound, quadratic in a trace x on [0,1].
        # Replacing p2+1 by 5 is conservative. The minimum is at x=1.
        def coefficient(x):
            return c*(4-Q(5,8)-Q(4,3)*(x+Q(1,2))+
                      (x*x+x/2+Q(3,16))/4)-3*b-15*k+3*k*(x+Q(1,2))
        assert c*(-Q(4,3)+Q(5,8))+3*k<0 and coefficient(Q(1))>0
        score=a+13*b+Q(273,8)*k-Q(455,64)*c
    visibility=(score-1)/(d-1)
    print("Isotropic equal-trace volume expectation",d,visibility,"Bernstein leaves",leaves,flush=True)
    return visibility

def verify_moments():
    return [moment_proof(3,(2787600,51600,0,194700)),
            moment_proof(4,(3444600,10150,15940,122390))]


class I:
    """Rational enclosure for the few algebraic constants and radicals."""
    def __init__(self,lo,hi=None):
        self.lo=Q(lo);self.hi=Q(lo if hi is None else hi)
    def __add__(self,x):
        x=iv(x);return I(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,x):return self+-iv(x)
    def __rsub__(self,x):return iv(x)+-self
    def __mul__(self,x):
        x=iv(x);vals=[a*b for a in (self.lo,self.hi) for b in (x.lo,x.hi)]
        return I(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=iv(x);assert x.lo*x.hi>0
        return self*I(1/x.hi,1/x.lo)
    def __rtruediv__(self,x):return iv(x)/self
    def sqrt(self):
        scale=10**22
        assert self.lo>=0
        return I(Q(isqrt(int(self.lo*scale**2)),scale),Q(isqrt(int(self.hi*scale**2))+1,scale))
def iv(x):return x if isinstance(x,I) else I(x)
def between(z,a,b):return Q(a)<z.lo<=z.hi<Q(b)

def certify_weights(d,v,a,b):
    n=d*d;g=(1-a-d*b)/(n-1);eta=Q(1,100000)
    k=(1+(d-1)*v)/d;T=I(k/(1-k)).sqrt()
    assert a>0 and 0<a+b<1 and b<0 and b+g>0
    def upper_z(x):
        V=(d-1)*(1-x)
        h=max(Q(0),(T-1/I(V).sqrt()).hi) if V else 0
        return eta+(1-(a+b)*x)*h*h
    stack=[(Q(0),Q(1),0)];count=0
    while stack:
        lo,hi,depth=stack.pop()
        z=upper_z(lo)
        if hi*max(Q(0),z-a)**2/(4*z)<=g+b*hi:
            count+=1
            continue
        assert depth<35
        mid=(lo+hi)/2
        stack.extend(((lo,mid,depth+1),(mid,hi,depth+1)))
    print("All isotropic radii, weighted-polar DPP",d,v,"intervals",count)

def benchmarks():
    import verify_threshold as seed
    import master_dual as eisen
    # Explicit labeled Hesse Gram entries, with both signs of the fiducial.
    for sign,counts in [(-1,{0:12,3:72}),(1,{0:3,1:18,3:54,4:9})]:
        rays=[]
        for shift in range(3):
            for ph in [(1,0),(0,1),(-1,-1)]:
                h=[(0,0),(1,0),(sign*ph[0],sign*ph[1])]
                rays.append(h[shift:]+h[:shift])
        assert all(eisen.norm(eisen.dot(x,y))==1 for x,y in combinations(rays,2))
        dets=Counter()
        for x,y,z in combinations(rays,3):
            r,s=eisen.mul(eisen.mul(eisen.dot(x,y),eisen.dot(y,z)),eisen.dot(z,x))
            dets[2+2*r-s]+=1 # 8 det Gram
        assert dets==counts
    d,m,h=[I(*root) for root in (seed.d,seed.m,seed.h)]
    R=(h+m+d)*(h+m+d)/3
    t3=(R-1)/2
    assert between(t3,'.79312841385727','.79312841385728')
    # Constant diagonal of sqrt(G) converts the Hesse spectral identity to t3.
    # If y=sqrt eigenvalue sum, (y²−3)²/4=9/4+2y sqrt(3/8).
    # The t variable has the standard cos(pi/9) cubic by sixth-root selection.
    def tc(t):
        y=(6*t-1)/4
        return 8*y**3-6*y-1
    assert tc(Q('.79312841385727'))<0<tc(Q('.79312841385728'))
    # Polynomial factorization at five nodes certifies this degree-four identity.
    for x in map(Q,range(5)):
        assert (36*x*x-9)**2-72*(1+2*x)==9*(2*x+1)*(72*x**3-36*x*x-18*x+1)
        assert tc(x)==Q(3,8)*(72*x**3-36*x*x-18*x+1)
    # For det=1/8 isolate the largest-real-root equation in L=tr sqrt G.
    # Monotone above sqrt(6), so all signs are exact.
    def score(D,lo,hi):
        detroot=I(D).sqrt()
        def polynomial(l):
            return (l*l-3)**2/4-Q(9,4)-2*l*detroot
        lo=Q(lo);hi=Q(hi)
        assert lo>Q(5,2) and polynomial(lo).hi<0<polynomial(hi).lo
        return I(lo*lo/3,hi*hi/3)
    score(Q(1,8),'2.657','2.659')
    # Refine by bisection of the rational squared polynomial.
    lo,hi=Q('2.657'),Q('2.659')
    for j in range(80):
        z=(lo+hi)/2;val=((z*z-3)**2/4-Q(9,4))**2-4*z*z/8
        if val>0:hi=z
        else:lo=z
    r1=I(lo*lo/3,hi*hi/3)
    alt=(Q(3,4)*R+Q(1,6)*Q(8,3)+r1/12-1)/2
    assert between(alt,'.7901821127884','.7901821127885')
    # Five-outcome obstruction. A rational algebraic definition of its tetrahedron
    # is the Bloch representation of the four sign vectors of product +1 / sqrt(3).
    signed=[x for x in product((-1,1),repeat=3) if prod(x)==1]
    assert all(sum(x*y for x,y in zip(a,b))==-1 for a,b in combinations(signed,2))
    h2=I(Q(2,3)).sqrt();v=(1+h2)/(4-2*h2);q=(1-v)/3
    dual=v*(1-h2)+q*(1-2*h2)
    assert between(v,'.76742346141747','.76742346141748') and dual.lo>0
    assert (q*(2*h2-1)).lo>0
    assert (1-4*q).lo>0
    # Scalar identities for the block simulator after clearing 4-2w.
    for w in map(Q,[0,1,2,3]):
        assert (1+w)==(1-w)+(4-2*w-2*(1-w))*w
        assert 4-2*w-(1+w)==3*(1-w)
    u=(h+m)/(3-d);t=(4*u*u-1)/3;b=Q(-17,25)
    c=(1-t)*(1+4*b+d)/4
    y=t*(1+b)+c;sf=3*y;ss=2*t-t*(b+d)-c
    active=d+(3-d)*u*u+3*b
    assert (-t*(b+d)-c).lo>0 and sf.lo>0
    block=R+3*b
    vp=t-4*t*(active-block)/(3*ss+sf)
    assert between(vp,'.78076729060544','.78076729060545')
    assert (R-(1+I(3).sqrt()/2+d)).lo>0
    for pattern,_,nums in seed.DATA:
        if pattern==[0,1,3,9]:continue
        total=sum(nums[:3])+nums[9]+sum(a*b for a,b in zip(Counter(pattern).values(),nums[10:]+[0]))
        ceiling=Q(total,10**7)+Q(6,10**7)+Q(1,100000)
        nf=pattern.count(9)
        assert (t*(ceiling-active)+(t-vp)*(nf*sf+(4-nf)*ss)/4).hi<0
    # For singular-value tilt lambda the score is 3b+d-d lambda²+(h+m+d lambda)²/3.
    # The maximizing lambda solves d(h+m+d lambda)=3d lambda.
    assert 0<u.lo<=u.hi<1
    # -curvature in the genuine tilt parameter, and exact stationary match.
    assert (d-d*d/3).lo>0
    for e0 in (Q(1,2),Q(3,4)):
        for hm in (Q(2),Q(5,2)):
            us=hm/(3-e0)
            assert hm+e0*us==3*us
            assert e0*(1-us**2)+(hm+e0*us)**2/3==e0+(3-e0)*us**2
    print("Hesse, non-Hesse SIC, flagged tetrahedron and flagged Hesse comparisons passed.")

def verify():
    v3,v4=verify_moments()
    assert v3>Q(77,100) and v4>Q(75,100)
    for d,v,a,b in [(3,Q(757,1000),Q(715,1000),Q(-56,1000)),
                    (4,Q(723,1000),Q(765,1000),Q(-21,1000))]:
        certify_weights(d,v,a,b)
        # Anisotropy extension for ANY traces: per-label ceiling on maximal
        # eigenvalue divided by mean eigenvalue on the contact complement.
        target={3:Q(3,4),4:Q(65,100)}[d]
        assert (1-target)/(1-v)>({3:Q(1028,1000),4:Q(1263,1000)}[d])
        # Two-point spectral moment identity at the unweighted limiting example.
        # Orthogonal columns plus a rare uniform ray: rank-two Gram sector
        # has eigenvalues 1 +/- sqrt(1-1/d).
        k0=(1+1/I(d).sqrt())/2
        vis=(d*k0-1)/(d-1)
        print("Sharp isotropic unweighted expectation infimum",d,
              f"[{vis.lo*10**12//1}, {vis.hi*10**12//1+1}]/10^12")
    # Exact rational polynomial identity behind the 2-node moment lemma.
    # Its left member is (y-l)^2(y-h)^2(y²+2(l+h)y+lh).
    for l,h in ((Q(1,3),Q(7,4)),(Q(3,4),Q(5,4))):
        s=l+h;p=l*h
        coeff=multiply([{(1,):1,(0,):-l}]*2+[{(1,):1,(0,):-h}]*2+
                       [{(2,):1,(1,):2*s,(0,):p}],1)
        assert coeff[(1,)]==coeff[(5,)]==0 and coeff[(3,)]==2*s**3
        assert coeff[(6,)]==1 and coeff[(0,)]==p**3
    benchmarks()
    print("All dual weighted-polar checks passed.")

if __name__=="__main__":verify()
