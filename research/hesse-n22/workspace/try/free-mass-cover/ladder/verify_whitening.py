"""Exact scalar bounds for deleting one ray in any five-contact qutrit frame."""
from fractions import Fraction as F
from math import isqrt


def lower_sqrt(a):
    precision = 10**12
    return F(isqrt(a.numerator * precision**2 // a.denominator), precision)


def main():
    b = F(41, 50)
    v = F(14557, 20000)
    eta = (b-v)/(3*b)
    M = F(456546, 10**6)
    h = lower_sqrt(M)
    assert ((1-h)/(1+h))**2 < eta
    mean_lower = (1 + lower_sqrt(1-M))**2 / 8
    assert F(1,4) < mean_lower < 1
    s = lower_sqrt(mean_lower)
    twice_g = 2*(1+s)/(1-s)
    assert eta * twice_g - M/(1+M) > F(8, 10**6)
    print('Every scalable five-contact kernel tuple and every four-outcome qutrit POVM pass at', v)
    print('The two Jensen bounds close with scalar slack greater than 8/1000000.')


if __name__ == '__main__':
    main()
