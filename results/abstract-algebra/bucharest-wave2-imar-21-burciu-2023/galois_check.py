"""For each valid ring from qg_dual.ring: list the c (q = exp(pi i c / l)) for which the
categorical dimensions dim_q(V_lam) equal FPdim (pseudo-unitary Galois conjugate)."""
import sys, math
sys.path.insert(0, '.')
import numpy as np, qg_dual as Q

def dims(t, l, alc, c):
    A, d, G, W, sgn, ths, thl, m = Q.setup(t)
    r = len(d); rho = np.ones(r)
    Wm = np.array(W); sg = np.array(sgn, float)
    def E(a, b):
        wa = np.einsum('i,kij->kj', a, Wm)
        return (sg * np.exp(2j*np.pi*c*(wa @ G @ b)/l)).sum()
    den = E(rho, rho)
    return np.array([E(a+rho, rho)/den for a in alc])

for t, l, w in [('G2',10,'s'),('G2',11,'s'),('G2',13,'s'),('G2',14,'s'),('B3',9,'s'),('B3',11,'s'),('G2',8,'s')]:
    alc, T = Q.ring(t, l, w)
    res = Q.analyse(alc, T)
    FP = T[res['fp']].real
    good = [c for c in range(1, 4*l) if math.gcd(c, 4*l) == 1 and np.allclose(dims(t, l, alc, c), FP, atol=1e-8)]
    print(t, l, 'rank', len(alc), 'pseudo-unitary conjugates c =', good)
