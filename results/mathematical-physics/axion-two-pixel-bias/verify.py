#!/usr/bin/env python3
"""Exact Fourier arithmetic and deterministic numerical illustrations.

No third-party Python dependencies. The numerical section is a smoke test,
not a numerical substitute for the uniform alias or minimax proof.
"""
from cmath import exp
from fractions import Fraction
from math import cos, factorial, pi, sin
import argparse


def fejer(s, k):
    return max(Fraction(0), 1 - Fraction(abs(k), s))


def check_fourier(max_q):
    count = 0
    for q in range(1, max_q + 1):
        n = 4*q + 1
        cutoff = {k: 2*fejer(2*q, k) - fejer(q, k)
                  for k in range(-2*q, 2*q + 1)}
        assert cutoff[0] == 1
        assert all(value == 0 for k, value in cutoff.items() if abs(k) >= 2*q)
        for j in range(-q, q+1):
            # Exact discrete character average of exp(i(j-k) theta_r).
            effective = {k: value for k, value in cutoff.items()
                         if value != 0 and (j-k) % n == 0}
            assert effective == {j: Fraction(1)}
            count += 1
    return count


def integral_exp(freq, a, b):
    if freq == 0:
        return b-a
    mid, half = (a+b)/2, (b-a)/2
    return 2*sin(freq*half)/freq * exp(1j*freq*mid)


def score(b, m, phase=0):
    u = exp(1j*phase) * integral_exp(m-b, 0, .25)
    v = exp(1j*phase) * integral_exp(m-b, .625, 1)
    return (v*u.conjugate()).imag


def trig_fejer(s, t):
    return abs(sum(exp(1j*j*t) for j in range(s)))**2/s


def numerical_smoke():
    I = (-.5, .5)
    radius, h, m = .625, .125, .173
    brightness_product = .25 * .375
    points = [(2*pi*j/301, j) for j in range(301)]
    for q in (1, 2, 3, 4, 5, 6):
        grid = [2*pi*j/(4*q+1) for j in range(4*q+1)]
        ys = [score(radius*cos(theta), m) for theta in grid]
        worst = 0.
        for t, _ in points:
            weights = [(2*trig_fejer(2*q, t-theta)-trig_fejer(q, t-theta))
                       / len(grid) for theta in grid]
            assert abs(sum(weights)-1) < 1e-12
            assert sum(map(abs, weights)) <= 3+1e-12
            worst = max(worst, abs(score(radius*cos(t),m)-
                                   sum(w*y for w,y in zip(weights,ys))))
        bound = 4*brightness_product*radius**(q+1)/factorial(q+1)
        assert worst <= bound+1e-12
        print(f"q={q:>2}  sample max error {worst:.3g}; analytic bound {bound:.3g}")

    def averaged(t):
        n = 512
        # Composite midpoint integration against an even C^1 quartic kernel.
        us = [-h + (i+.5)*(2*h/n) for i in range(n)]
        weights = [(1-(u/h)**2)**2 for u in us]
        return sum(w*score(t+u,m) for u,w in zip(us,weights))/sum(weights)

    assert abs(averaged(m)) <= 1e-15
    for j in range(101):
        t = I[0]+j*(I[1]-I[0])/100
        assert abs(score(t, m, phase=1.214)-score(t,m)) < 1e-15
        if t != m:
            assert averaged(t)*(t-m) < 0
    print("Numerical checks: common phase cancels, and even averaging preserves the root.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--max-q", type=int, default=64)
    args = p.parse_args()
    if args.max_q < 1:
        p.error("--max-q must be positive")
    print(f"Exact Fourier mode checks passed: {check_fourier(args.max_q)}")
    numerical_smoke()
