# q = rho_Q^s family:  ratio(u) = |S^{d-2}| avg_{u^perp} q / (A_Q(u) * int_S rho q);  counterexample iff min_u ratio > 1
import numpy as np, sys
from scipy import special
exec(open('cube_lp.py').read().split("centers = fold")[0].replace("d = int(sys.argv[1])", "d = int(sys.argv[1]); _=0"))
rng = np.random.default_rng(3)
S1 = 2*np.pi**(d/2)/special.gamma(d/2); S2 = 2*np.pi**((d-1)/2)/special.gamma((d-1)/2)
Th = sph(1000000); rh = 1/(2*np.abs(Th).max(1))
spec = []
for k in range(1, d+1):
    v = np.zeros(d); v[:k] = 1/np.sqrt(k); spec.append(v)
U = np.vstack([np.array(spec), fold(sph(60))])
As = np.array([A_cube(u) for u in U])
MC = 100000
Xs = []
for u in U:
    X = rng.standard_normal((MC, d)); X -= np.outer(X@u, u); X /= np.linalg.norm(X, axis=1, keepdims=True); Xs.append(1/(2*np.abs(X).max(1)))
import os
for s in [float(a) for a in os.environ["SLIST"].split(",")]:
    W = S1*np.mean(rh**(1+s))
    r = np.array([S2*np.mean(x**s) for x in Xs])/(As*W)
    print(f'd={d} s={s:5}: min ratio {r.min():.4f} at dir #{r.argmin()} (k={r.argmin()+1 if r.argmin()<d else "rand"})')
