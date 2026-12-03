"""Exact scalar checks in the four-dimensional three-ray selection proof."""
from fractions import Fraction as F
from itertools import product


def cubic_bernstein(poly, left, right):
    step = (right-left)/3
    first, one, two, last = [poly(left+j*step) for j in range(4)]
    a = 27*one-8*first-last
    b = 27*two-first-8*last
    return first, (2*a-b)/18, (2*b-a)/18, last


def gate():
    u = F(2087,2500)
    a = F(7039,10000)
    cap = F(331,1000)
    cut = F(16089,10000)
    assert a*a < 3*(1-u)
    assert 1 < cut and cut*cut < 3
    assert max(cut*(cut-a)**2/4, cut*(3-cut*cut)/2) < cap

    # Both sides have degree at most two in each singular value.
    for h,m,l in product(range(3), repeat=3):
        e = (h*m)**2+(h*l)**2+(m*l)**2
        assert (h*m+h*l-m*l)**2 == e+2*(h-m-l)*h*m*l

    n = 15
    r = F(n,n-1)
    pmax = 1-F(5,12)/u**2
    assert pmax < F(1,2)
    assert 3*r-2-2*r*(pmax+F(2,n)) > 0
    assert (3*r-2)/n-2*r/(n*n) == r-1
    prob = F((n-1)*(n-2),n*n)
    assert 3*r/2 > 9*u*u/4
    assert F(9,4) > 9*u*u/4

    def margin(t):
        return 3*r*(1-t)+12*a*t*(2*t-1)**2/(prob*cap)-9*u*u/4

    endpoints = [F(1,2)+F(i,1200) for i in range(101)]
    assert endpoints[-1] == F(7,12)
    least = min(min(cubic_bernstein(margin,left,right))
                for left,right in zip(endpoints,endpoints[1:]))
    assert least == F(225789311,3012100000000) > 0
    mixed = u-2*(1+u)*F(71,5000)
    assert mixed == F(4891823,6250000) > F('0.78233002283306')
    print(f'Four-dimensional rank-one cost visibility {u}; cubic margin >= {least}.')
    print(f'Secondary spectral fraction <= 71/5000 gives visibility >= {mixed}.')


if __name__=='__main__':
    gate()
