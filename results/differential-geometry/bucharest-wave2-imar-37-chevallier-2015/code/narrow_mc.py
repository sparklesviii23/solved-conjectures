# Monte Carlo cross-check of R(u) = [A_Delta/V_Delta]/A_Q for the narrow-pyramid layer (thin-layer limit).
import numpy as np, sys
from narrow_pyr import R
d, s0 = int(sys.argv[1]), float(sys.argv[2]); rng = np.random.default_rng(7)
def dens0(vals, w, h):  # weighted density at 0
    return (w*(np.abs(vals) < h)).sum()/(w.sum()*2*h)
for trial in range(4):
    u = np.ones(d) if trial == 0 else np.abs(rng.normal(size=d)); u /= np.linalg.norm(u)
    n = 4_000_000; h = 0.01
    Xq = rng.random((n, d)) - 0.5; aq = dens0(Xq@u, np.ones(n), h)
    # layer: facet index i, sign; x' uniform in facet, weight tau = (s0 - 2||x'||_inf)_+
    i = rng.integers(0, d, n); sg = rng.choice([-1, 1], n)
    Y = rng.random((n, d)) - 0.5; Y[np.arange(n), i] = 0.5*sg
    Z = Y.copy(); Z[np.arange(n), i] = 0; tau = np.maximum(s0 - 2*np.abs(Z).max(1), 0)
    ad = dens0(Y@u, tau, h)
    print('u', np.round(u[:4],3), 'MC R', round(ad/aq,4), 'quadrature R', round(R(u, s0),4), flush=True)
