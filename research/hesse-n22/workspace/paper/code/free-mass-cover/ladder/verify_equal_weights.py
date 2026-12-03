"""Rational interval bounds for canonical four-ray subsets in tight qutrit frames."""
from fractions import Fraction as F
from math import isqrt, comb

P = 10**12

class Interval:
    def __init__(self, lo, hi=None):
        if isinstance(lo,Interval):
            self.lo,self.hi=lo.lo,lo.hi
            return
        hi=lo if hi is None else hi
        self.lo=F((F(lo)*P).__floor__(),P)
        self.hi=F((F(hi)*P).__ceil__(),P)
        assert self.lo<=self.hi

    def __add__(self,x):
        y=Interval(x);return Interval(self.lo+y.lo,self.hi+y.hi)
    __radd__=__add__
    def __neg__(self):
        return Interval(-self.hi,-self.lo)
    def __sub__(self,x):
        return self+(-Interval(x))
    def __rsub__(self,x):
        return Interval(x)-self
    def __mul__(self,x):
        y=Interval(x)
        z=[u*v for u in (self.lo,self.hi) for v in (y.lo,y.hi)]
        return Interval(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(self,x):
        y=Interval(x);assert y.lo>0
        return self*Interval(1/y.hi,1/y.lo)
    def __rtruediv__(self,x):
        return Interval(x)/self
    def root(self):
        assert self.hi>=0
        q=max(0,self.lo)
        lo=isqrt(q.numerator*P*P//q.denominator)
        q=self.hi
        hi=isqrt(q.numerator*P*P//q.denominator)+1
        return Interval(F(lo,P),F(hi,P))
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        a=Interval(1)
        for _ in range(n):a*=self
        return a

def min_i(a,b):
    a,b=Interval(a),Interval(b)
    return Interval(min(a.lo,b.lo),min(a.hi,b.hi))
def max_i(a,b):
    return -min_i(-Interval(a),-Interval(b))

def bound(n,mu,v):
    I=Interval
    mu=I(mu);m=n-1;gamma=I(n)/3;nb=comb(m,3);C=comb(m-2,2)
    low=max_i(0,gamma-1-(n-2)*mu);e=6*(1-mu)
    emax=min_i(I(16)/3,6*(1-low))
    sd=(16-3*e).root()/3
    dd=(I(4)/3-2*sd)*(I(4)/3+sd)**2
    su=max_i(0,16-3*emax).root()/3
    du=(I(4)/3+2*su)*(I(4)/3-su)**2
    assert dd.lo>0
    sl=(4+2*e.root()).root()
    sl=(4+2*(e+2*dd.root()*sl).root()).root()
    zl=dd.root()/I(12).root();zh=min_i(F(4,9),du.root()/sl)
    center=2+(zl+zh)/2;err=(zh-zl)/2
    H=(m-2)*gamma**2;mean=(H+gamma**2*(gamma-1))/nb
    tri_up=min_i(1,1-3*low+2*mu*mu.root())
    tri_lo=max_i(0,1-3*mu-2*mu*mu.root())
    mean-=(tri_up-tri_lo)**2/(16*H/nb)
    mean_root=dd.root()+(mean-dd)/(dd.root()+du.root())
    z=max_i(zl,mean_root/I(12).root())
    D=H*(e+8*z+5*z*z+2*z*(e+8*zl+4*zl*zl).root())
    K=gamma*mu
    L2=I(n)/6+max_i(0,F(5,6)*(n+n*mu*(gamma-1)-F(n*n,6))).root()
    R=min_i(2*mu*((gamma-1)*gamma-K),mu*(gamma-1)*gamma+(L2-1-mu)*K)
    c=center**2*C-2*center*(m-3)*(2*gamma-3)+(2*gamma-3)**2
    assert (c-2*mu*(m-4)).lo>0 and (c+(m-4)*(L2-1-mu)).lo>0
    L=((c*K+(m-4)*R).root()+err*(C*K).root())**2
    result=F(41,50)*(1-3*L/D)
    assert result.lo>v
    print('n =',n,'certified at',v,'by the common four-subset Gram sum.')

if __name__=='__main__':
    bound(7,F(59,250),F(7,10))
    bound(8,F(6,25),F(7,10))
    bound(9,F(501,2000),F(7,10))
