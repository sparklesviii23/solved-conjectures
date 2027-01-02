"""Scalar checks for the large qutrit contact exclusion. No dependencies."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

def root_upper(a):
    assert a >= 0
    return F(isqrt((a.numerator * 10**20) // a.denominator) + 1, 10**10)

V = F('0.79313')
alpha = (1 - V)/3
E = F('.016')
b = F('.395')
W4 = F('.8460376')
W5 = F('.796')
Q = F('.81649')
G = (W5 - V)/(3*W5)
s0 = F('.067')
beta = F('.048')
d = (1-Q)/2
cap = G - beta * (d-alpha)

def basic():
    assert (49*W4-16)**2 < 648
    assert 3*Q*Q < 2
    g = (W4-V)/(3*W4)
    D = F('.08')
    assert D < 4*g/(1+g)**2
    p = b/(2-b)
    c = 2*E/(2-b)
    assert c < F('0.1') and p*p < D
    assert (1+c/2)**2 < (1-p*p)/(1-D)
    assert cap > 0 and s0**2 <= G*(1-E) + beta*alpha
    print('Four-ray deletion and rotation constants passed.')

def prove(r0,r1,a0,a1):
    if r0*r0>E:
        return 0
    u = min(s0,r1)
    w = max(r1-s0,0)
    k = F('.002248')
    assert 0<k<1 and (1-k)**2 < 1-u*u
    R = root_upper((E-r0*r0)*(1-b)/b)
    z = r1*a1+R
    L = k*a1+u*R
    M = w*a1+k*R+L*a1*z
    H = cap+beta*(d-Q*z*z)
    if H>0 and M*M/H+L*L*(1-a0*a0)/cap < 1:
        return 1
    assert r1-r0 > F('0.00000001') or a1-a0 > F('0.00000001')
    if 8*(r1-r0)>a1-a0:
        t=(r1+r0)/2
        return prove(r0,t,a0,a1)+prove(t,r1,a0,a1)
    t=(a1+a0)/2
    return prove(r0,r1,a0,t)+prove(r0,r1,t,a1)

if __name__=="__main__":
    basic()
    assert F('.127')**2>E
    print('All complementary estimates passed on', prove(F(0),F('.127'),F(0),F(1)), 'boxes.')
