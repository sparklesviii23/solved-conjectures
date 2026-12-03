"""Part 3: closed form for the three-ray family (psi_1, psi_2, e_3), |<psi_1,psi_2>| = t, e_3 orthogonal to both.
Coordinates: bisector e_1, antibisector e_2; psi_{1,2} = (c, +-d, 0), c^2 = (1+t)/2, d^2 = (1-t)/2, s = sqrt(1-t^2) = 2cd.
Ansatz read off the numerical saddle (ppo_explore.py), tau = (1-v)/3:
  family A (weight 1-pi): u_3 = (0, sin a, e^{i phi} cos a), u_{1,2} = (1, +-cos a, -+ e^{i phi} sin a)/sqrt2, labels (1,2,3), phi averaged
  family B (weight pi):   (1,1,0)/sqrt2 -> label 1, (1,-1,0)/sqrt2 -> label 2, e_3 -> label 1 or 2 (half each)
  label 3:  leakage sin^2 a |e_2><e_2|  <= tau (1-pi)                         =>  sin^2 a = tau
  label 1:  e_3 e_3 entry (1-pi) sin^2 a/2 + pi/2 = tau (1 + pi/2)            =>  pi = tau/(1 - 2 tau)
            q q entry     (1-pi)(c cos a - d)^2/2 + pi (c-d)^2/2 = tau (1 + pi/2)
  =>  E(t, tau) := (1-3tau) [1 - tau(1+t)/2 - s sqrt(1-tau)] + tau (1-s) - tau (2-3tau) = 0.
At tau = 1/12:  63 - 3t = (8 + 12 sqrt33) sqrt(1-t^2)."""
import sys
import mpmath as mp, sympy as sp
mp.mp.dps = 60
def E(t, tau): s = mp.sqrt(1 - t*t); return (1 - 3*tau)*(1 - tau*(1 + t)/2 - s*mp.sqrt(1 - tau)) + tau*(1 - s) - tau*(2 - 3*tau)
def tau_of_t(t): return mp.findroot(lambda x: E(mp.mpf(t), x), mp.mpf("0.05"))
t0 = mp.findroot(lambda t: 63 - 3*t - (8 + 12*mp.sqrt(33))*mp.sqrt(1 - t*t), mp.mpf("0.6063"))
print("t0 =", mp.nstr(t0, 52)); print("D0 = 1 - t0^2 =", mp.nstr(1 - t0*t0, 52)); print("check E(t0, 1/12) =", mp.nstr(E(t0, mp.mpf(1)/12), 5))
x = sp.symbols("x"); r33 = sp.sqrt(33)
# closed form: (63-3t)^2 = (8+12 sqrt33)^2 (1-t^2)  ->  t = [189 -+ (8+12 sqrt33) sqrt((8+12 sqrt33)^2 + 9 - 3969)] / ((8+12 sqrt33)^2 + 9)
K = (8 + 12*r33)**2; quad = sp.expand((63 - 3*x)**2 - K*(1 - x**2)); roots = sp.solve(quad, x)
for r in roots: print("root of the quadratic over Q(sqrt33):", sp.radsimp(sp.simplify(r)), "=", sp.N(r, 30))
mpoly = sp.minimal_polynomial([r for r in roots if abs(sp.N(r) - 0.6063) < 1e-3][0], x); print("minimal polynomial of t0:", sp.factor(mpoly))
print("  value at t0:", mp.nstr(mp.polyval([mp.mpf(int(cf)) for cf in sp.Poly(mpoly, x).all_coeffs()], t0), 5))
D = sp.symbols("D"); mD = sp.minimal_polynomial(1 - [r for r in roots if abs(sp.N(r) - 0.6063) < 1e-3][0]**2, D); print("minimal polynomial of D0:", sp.factor(mD))
print("  value at D0:", mp.nstr(mp.polyval([mp.mpf(int(cf)) for cf in sp.Poly(mD, D).all_coeffs()], 1 - t0*t0), 5))
print("tilt law: sin^2 alpha(t) = tau(t) with E(t, tau) = 0; at t0: alpha = asin(1/sqrt12) =", mp.nstr(mp.asin(1/mp.sqrt(12)), 20), "rad; pi = 1/10")
if len(sys.argv) > 1:
    import numpy as np
    from lock import Lock
    L = Lock(3)
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, float(t0), 0.65, 0.7, 0.8, 0.9, 0.95):
        tau = tau_of_t(t); R = np.array([[1, 0, 0], [t, np.sqrt(1 - t*t), 0], [0, 0, 1]], complex); v = L.best(R, lo=0.3, hi=1.0, steps=34)[0]
        print("t %.6f: closed form v = 1 - 3 tau = %.9f | lock SDP %.9f | diff %+.1e | alpha %.6f rad, pi %.6f" % (t, 1 - 3*tau, v, float(1 - 3*tau) - v, mp.asin(mp.sqrt(tau)), tau/(1 - 2*tau)))
