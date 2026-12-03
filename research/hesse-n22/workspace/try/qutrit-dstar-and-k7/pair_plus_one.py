"""Three-label lock on (psi_1, psi_2, e_3) with |<psi_1,psi_2>| = t and e_3 orthogonal to both (floating point)."""
import numpy as np
from scipy.optimize import brentq
from lock import Lock
L = Lock(3)
def val(t, steps=40):
    R = np.array([[1, 0, 0], [t, np.sqrt(1 - t*t), 0], [0, 0, 1]], complex); return L.best(R, lo=0.3, hi=1.0, steps=steps)
for t in (0.2, 0.4, 0.5, 0.6, 0.7, 0.8):
    v, x = val(t); st = L.stats(x); s = np.sqrt(1 - t*t)
    print("t=%.2f D=%.4f  value %.8f | t_i %s s_i %s |b_i| %s | candidates: 1-(1-s)/2*... (1+2s)/3=%.6f (3s+1)/4=%.6f" % (t, 1-t*t, v, np.round([a[0] for a in st], 4).tolist(), np.round([a[1] for a in st], 4).tolist(), np.round([a[2] for a in st], 4).tolist(), (1+2*s)/3, (3*s+1)/4))
t0 = brentq(lambda t: val(t)[0] - 0.75, 0.5, 0.7, xtol=1e-9); D0 = 1 - t0*t0
print("crossing: t0 = %.8f, D0 = 1 - t0^2 = %.8f ; sqrt(2/5) = %.8f ; s0 = sqrt(D0) = %.8f" % (t0, D0, np.sqrt(0.4), np.sqrt(D0)))
