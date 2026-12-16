# Independent check of a counterexample to LSI(1/2) for Q=0 on the circle (arXiv 1511.05274, Conjecture 2).
# LSI(rho): E(mu) - E(alpha) <= I(mu)/(4 rho); rho=1/2:  I(mu) >= 2 E(mu).
# mu = f dx, f = (1/2pi)(1 + sum a_n cos nx + b_n sin nx).
# E(mu) = -\iint log|e^{ix}-e^{iy}| dmu dmu = sum_n |mu^(n)|^2/n = sum (a_n^2+b_n^2)/(4n)     [E(alpha)=0]
# Hmu(x) = p.v. \int cot((x-y)/2) mu(dy) = conjugate function = sum a_n sin nx - b_n cos nx
# I(mu) = \int Hmu^2 dmu   (Q=0; the (\int Q' dmu)^2 term vanishes)
# I is a trig polynomial integral of degree <= 3D: N-point rectangle rule with N > 3D is exact.
import math, sys
from fractions import Fraction as Fr
coef = [tuple(map(float, l.split()[1:])) for l in open(sys.argv[1] if len(sys.argv)>1 else "best_lsi.txt")]
D = len(coef)
def run(scale=1.0):
    a = [c[0]*scale for c in coef]; b = [c[1]*scale for c in coef]
    E = math.fsum((a[n]**2 + b[n]**2)/(4*(n+1)) for n in range(D))
    N = 64*D
    I = 0.0; terms=[]
    for k in range(N):
        x = 2*math.pi*k/N
        f = (1 + sum(a[n]*math.cos((n+1)*x) + b[n]*math.sin((n+1)*x) for n in range(D)))/(2*math.pi)
        H = sum(a[n]*math.sin((n+1)*x) - b[n]*math.cos((n+1)*x) for n in range(D))
        terms.append(H*H*f)
    I = math.fsum(terms)*2*math.pi/N
    # positivity: min of g = 1 + sum ... on a fine grid, minus Lipschitz slack
    M = 200000; lip = sum((n+1)*(abs(a[n])+abs(b[n])) for n in range(D))
    gmin = min(1 + sum(a[n]*math.cos((n+1)*x) + b[n]*math.sin((n+1)*x) for n in range(D)) for x in (2*math.pi*j/M for j in range(M)))
    return E, I, gmin, gmin - lip*math.pi/M
E, I, gmin, glow = run()
print(f"E = {E:.12f}\nI = {I:.12f}\nI/E = {I/E:.9f}  (LSI(1/2) requires >= 2)")
print(f"min density*2pi on grid = {gmin:.6e}; certified lower bound = {glow:.6e}  (must be >= 0)")
print("check E via direct double integral of -log|z-w| (midpoint, smooth kernel-free check skipped); Fourier formula exact.")
