"""Floating-point samples of the curvature of capacity in linear power, for the test links.

A positive value shows a non-concave point. A negative value for all samples is not a proof of concavity.
Needs numpy.
"""
import numpy as np
from link_table import matrix, noise_ratio

K, x, rng = 40, np.linspace(-1, 1, 40), np.random.default_rng(0)
tangent = np.linalg.svd(np.ones((1, K)))[2][1:].T     # directions that keep the total power


def largest_curvature(p, M):
    l = M@p; A = (np.eye(K) + M)/(p + l)[:, None]; B = M/l[:, None]
    return np.linalg.eigvalsh(tangent.T@(B.T@B - A.T@A)@tangent)[-1]/np.log(2)/K**2


if __name__ == "__main__":
    print("shape  dB/amp  largest curvature in 600 random profiles")
    for name, shape in (("tilt", x/2), ("peak", np.exp(-x**2/.02))):
        for ripple in (0, .25, .5, .75, 1., 1.5, 2.):
            M = matrix(10**(ripple*shape/10), noise_ratio())
            top = max(largest_curvature(rng.dirichlet(np.full(K, rng.choice([1, 5, 30]))), M) for _ in range(600))
            print(f"{name}   {ripple:5.2f}  {top:+.4f}  {'non-concave point found' if top > 1e-9 else 'none found'}")
