# q==1 perturbative criterion (proof_attempt.md (P1)) for symmetric bodies of revolution:
#   c(K) = |S^{d-2}| |K| / (max_u A_K(u) * int_S rho_K) > 1  <=>  perturbative counterexample direction exists.
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
from rev1 import f, kap
def surf(n): return 2*np.pi**((n+1)/2)/gamma((n+1)/2)   # |S^n|
def cK(prof, zmax, rho_dir, d):
    V = kap(d-1)*quad(lambda z: prof(z)**(d-1), -zmax, zmax, limit=200)[0]
    th = np.linspace(0, np.pi/2, 181); A = np.array([f(prof, zmax, d, t) for t in th])*V
    intrho = surf(d-2)*quad(lambda p: rho_dir(p)*np.sin(p)**(d-2), 0, np.pi, limit=400)[0]
    return surf(d-2)*V/(A.max()*intrho), th[A.argmax()]
for d in [5, 8, 11, 14, 20, 30]:
    out = []
    for a in [0.3, 1, 3]:
        prof = lambda z, a=a: a
        rd = lambda p, a=a: min(1/max(abs(np.cos(p)),1e-300), a/max(np.sin(p),1e-300))
        c, tm = cK(prof, 1, rd, d); out.append((a, round(c,4), round(tm,3)))
    print(d, out, flush=True)
