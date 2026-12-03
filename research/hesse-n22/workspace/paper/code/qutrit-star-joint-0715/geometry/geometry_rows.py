"""Every-cost signed STAR test from weighted projector Gram data on a fixed geometry."""
from fractions import Fraction as F
from pairs import polynomials
from rows import root_upper

def coefficients(v,c,x):
    raw,same,bx,by,U,V=polynomials(v)
    w=[ci/3 for ci in c]
    I=range(len(c))
    def value(poly,z):
        return sum(k*z**n for n,k in enumerate(poly))
    for i in I:
        constant=raw-v+3*v*same*w[i]**2
        h=[]
        for j in I:
            z=x[i][j]
            if j==i:
                h.append(F(0))
                continue
            constant+=3*w[j]*(w[j]*value(U,z)+w[i]*value(V,z))
            h.append(3*w[j]*(w[j]*value(by,z)-w[i]*value(bx,z)))
        yield constant,h

def row_bounds(v,c,x):
    I=range(len(c))
    result=[]
    for i,(constant,h) in enumerate(coefficients(v,c,x)):
        p=sum(h[j]*x[i][j] for j in I)
        tr=sum(h)-p
        norm=sum(h[j]*h[k]*x[j][k] for j in I for k in I)
        disc=2*norm-2*p*p-tr*tr
        assert disc>=0
        result.append(constant+(tr-root_upper(disc))/2)
    return result

def transfer(c,bounds,m):
    return m*sum(ci*b for ci,b in zip(c,bounds))/3+(1-m)*min(bounds)

def band_floor(v,c,b,ml,mh):
    w=[ci/3 for ci in c]
    low=[max(ml,(1-v)/(v*(2-3*p))) for p in w]
    high=[min((3/(1-v)-2)*mh,(1+2*v)/(1-v+3*v*p),ml+(1-ml)/p) for p in w]
    if any(l>h for l,h in zip(low,high)):
        return None
    remaining=1-sum(p*s for p,s in zip(w,low))
    if remaining<0 or sum(p*s for p,s in zip(w,high))<1:
        return None
    score=sum(p*s*r for p,s,r in zip(w,low,b))
    for i in sorted(range(len(c)),key=b.__getitem__):
        take=min(remaining,w[i]*(high[i]-low[i]))
        remaining-=take
        score+=take*b[i]
    assert remaining==0
    return score

class Interval:
    def __init__(self,l,h=None):
        self.l=F(l);self.h=self.l if h is None else F(h)
        assert self.l<=self.h
    def __add__(self,b):
        if not isinstance(b,Interval):b=Interval(b)
        return Interval(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return Interval(-self.h,-self.l)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Interval):b=Interval(b)
        endpoints=[a*z for a in (self.l,self.h) for z in (b.l,b.h)]
        return Interval(min(endpoints),max(endpoints))
    __rmul__=__mul__
    def square(self):
        return Interval(0 if self.l<=0<=self.h else min(self.l**2,self.h**2),max(self.l**2,self.h**2))

def neighborhood(v,c,x,eps,ml,mh):
    # Disjoint interval coordinates give an outer relaxation of physical perturbations.
    def around(a,cap):
        scale=10**10
        return Interval(max(0,F(((a-eps)*scale).__floor__(),scale)),
                        min(cap,F(((a+eps)*scale).__ceil__(),scale)))
    w=[around(a/3,F(1,3)) for a in c]
    I=range(len(c))
    z=[[around(x[i][j],1) if i!=j else Interval(1) for j in I] for i in I]
    raw,same,bx,by,U,V=polynomials(v)
    def value(poly,arg):
        r=Interval(0)
        for a in reversed(poly):
            r=r*arg+a
        return r
    bounds=[]
    for i in I:
        C=raw-v+3*v*same*w[i].square()
        h=[]
        for j in I:
            if i==j:
                h.append(Interval(0))
                continue
            arg=z[i][j]
            C+=3*w[j]*(w[j]*value(U,arg)+w[i]*value(V,arg))
            h.append(3*w[j]*(w[j]*value(by,arg)-w[i]*value(bx,arg)))
        p=sum(h[j]*z[i][j] for j in I)
        tr=sum(h[j]*(1-z[i][j]) for j in I)
        N=sum(h[j].square() for j in I)+2*sum(h[j]*h[k]*z[j][k] for j in I for k in range(j))
        disc=2*N-2*p.square()-tr.square()
        assert disc.h>=0
        bounds.append(C.l+(tr.l-root_upper(disc.h))/2)
    low=[a.l*max(ml,(1-v)/(v*(2-3*a.l))) for a in w]
    high=[min(a.h*(3/(1-v)-2)*mh,a.h*(1+2*v)/(1-v+3*v*a.h),1-(1-a.h)*ml) for a in w]
    residual=1-sum(low)
    assert residual>=0 and sum(high)>=1 and all(l<=h for l,h in zip(low,high))
    score=sum(l*b for l,b in zip(low,bounds))
    for i in sorted(I,key=bounds.__getitem__):
        t=min(residual,high[i]-low[i]);score+=t*bounds[i];residual-=t
    assert residual==0
    return score

def verify(fixtures):
    from shared_tuple import family
    from replay import load,m,mmul
    v=F(143,200)
    geometries=[]
    for name,data in sorted(fixtures.items()):
        _,P,c,A,s=load(data)
        x=[[m.tr(mmul(a,b)) for b in P] for a in P]
        geometries.append((name,c,x,min(s)))
    for name,flux in [('central',('.48','.35','.63')),('isotropic Hesse',('.5','.5','.5')),('mixed Hesse',('.5','.5','.5'))]:
        c,x,p,s=family(list(map(F,flux)),[F(0)]*9,F('.63') if name=='central' else F(1))
        geometries.append((name,c,x,min(s)))
    for name,c,x,m0 in geometries:
        value=band_floor(v,c,row_bounds(v,c,x),m0,m0)
        assert value is not None and value>0
        print('Geometry-only Gate 0, binary alternative or STAR surplus >=',
              F((value*10**7).__floor__(),10**7),name,flush=True)
    for name,c,x,_ in geometries:
        for k in range(3,10):
            eps=F(1,10**k)
            score=neighborhood(v,c,x,eps,F(8,25),F(33,50))
            if score>0:break
        assert score>0
        print('All costs on joint weight/overlap neighborhood',name,'radius',eps,
              'middle-band surplus >=',F((score*10**7).__floor__(),10**7),flush=True)
