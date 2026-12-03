"""Uniform four-subset whitening bounds for six equal qutrit frame weights."""
from fractions import Fraction as F
from math import isqrt

SCALE = 10**12
def lower_root(q):
    return F(isqrt(q.numerator*SCALE**2//q.denominator), SCALE)
def upper_root(q):
    return lower_root(q)+F(1,SCALE)

def verify(mu,visibility,equiangular=False):
    alo=lower_root(mu);ahi=upper_root(mu)
    tlo=1-ahi
    ulo=1+alo
    A=(1/(tlo+lower_root(2*tlo)) + 1/(ulo+lower_root(2*ulo)))/2
    s=lower_root(ulo)+lower_root(tlo)
    q=(2+2*upper_root(F(2))/s)/(2+lower_root(F(2))*s)
    center=q if equiangular else F(18,25)
    variation=0 if equiangular else max(q-center,center-1/upper_root(F(2)))
    K=2*mu; R=2*mu*(2-K)
    assert 3+2*center-2*mu*q*q>0 and K<1
    L=(3+2*center)*K+2*variation*upper_root(3*K*R)+q*q*R
    denom=F(15) if equiangular else 10+4/(1-(1-ahi)*(1-mu)/4)
    b=F(41,50)
    assert b*(1-3*A*A*L/denom)>visibility
    print('Six equal weights, squared coherence at most',mu, 'pass at',visibility)

if __name__=='__main__':
    verify(F(27,100),F(7,10))
    verify(F(1,4),F(89,125))
    verify(F(1,5),F(743,1000),True)
