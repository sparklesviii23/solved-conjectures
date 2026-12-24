# Remark 3.5 (heuristic + exact numerics): I_{a,r} with a = floor(t n)+n0, r = floor((1-t) n)+r0, N = a+r-1.
# Saddle prediction: hdepth(S/I_{a,r})/n -> theta(t), where theta solves
#   max_y [ h(u,y) - g(A,b+y) ] = 0,  u = theta+t-1 (D-top/n), A = 1-theta (s/n), b = 1-t (r/n),
#   h(u,y) = u log u - y log y - (u-y) log(u-y),  g(A,v) = (A+v)log(A+v) - A log A - v log v,
#   saddle: 2y^2 + (A+2b-u) y - u b = 0.
# Replay: python3 remark35.py
import sys
import mpmath as mp
from math import comb, floor
from fractions import Fraction
mp.mp.dps = 30
def xl(z): return z*mp.log(z) if z > 0 else mp.mpf(0)
def Phi(th, t):
    u, A, b = th+t-1, 1-th, 1-t
    B = A + 2*b - u
    y = (-B + mp.sqrt(B*B + 8*u*b))/4
    return (xl(u)-xl(y)-xl(u-y)) - (xl(A+b+y)-xl(A)-xl(b+y))
def theta(t):
    lo, hi = mp.mpf(1)-t+mp.mpf(10)**-25, mp.mpf(1)-mp.mpf(10)**-25
    if Phi(hi, t) <= 0: return hi
    for _ in range(110):
        mid = (lo+hi)/2
        if Phi(mid, t) <= 0: lo = mid
        else: hi = mid
    return lo
def feasible(a, r, q):
    N = a+r-1
    if q <= r-1: return True
    s = N-q
    if s <= 1: return False
    m = q-r+1
    for j in range(1, m+1, 2):
        D = comb(m, j); A = comb(s+r+j-2, r-1+j); B = comb(s+j-1, j)
        if D > A-B: return False
    return True
def hdepth(a, r):
    N = a+r-1; q = N
    while not feasible(a, r, q): q -= 1   # downward closed (proof.md Lemma 2.3, same proof for general r)
    return q
if __name__ == '__main__':
    print('t      theta(t)')
    prev = None
    for k in range(0, 21):
        t = mp.mpf(k)/20
        th = theta(t) if 0 < t < 1 else (mp.mpf(1) if t == 0 else mp.mpf('0.5'))
        print('%.2f  %s' % (float(t), mp.nstr(th, 15)))
        if prev is not None: assert th <= prev + mp.mpf(10)**-20
        prev = th
    for t in ('0.99', '0.999', '0.9999', '0.01', '0.001'):
        print('theta(%s) = %s' % (t, mp.nstr(theta(mp.mpf(t)), 12)))
    print('theta(1/2) =', mp.nstr(theta(mp.mpf(1)/2), 25), ' alpha/2 =', mp.nstr(mp.mpf('1.81700703758459559282227977385601624')/2, 25))
    n0 = r0 = 2
    for t in (Fraction(1,4), Fraction(1,2), Fraction(3,4), Fraction(9,10)):
        th = theta(mp.mpf(t.numerator)/t.denominator)
        for n in (100, 200, 400):
            a = floor(t*n)+n0; r = floor((1-t)*n)+r0
            h = hdepth(a, r)
            t_ = float(t)
            print('t=%.2f n=%d a=%d r=%d hdepth=%d hdepth/n=%.5f theta=%.5f hdepth-theta*n=%.3f'
                  % (t_, n, a, r, h, h/n, float(th), h-float(th)*n), flush=True)
