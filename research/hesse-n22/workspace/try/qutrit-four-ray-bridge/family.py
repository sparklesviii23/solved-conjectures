"""FLOAT: lock along the reducible family R(h) = e0 (+) symmetric qubit cone with Bloch height h.
kappa*(R(h)) = (1+h)/(1-h)."""
import numpy as np, bridge as B
from scipy.optimize import brentq
def R(h):
    t = np.arccos(h) / 2
    return np.array([[1, 0, 0]] + [[0, np.cos(t), np.exp(2j*np.pi*k/3)*np.sin(t)] for k in range(3)])
if __name__ == "__main__":
  for h in [0.3, 0.35, 0.4, 0.42, 0.44, 0.46, 0.5]:
      r = R(h); print("h=%.3f kappa_formula=%.5f kappa*=%.5f eps4=%+.6f vis=%.5f" % (h, (1+h)/(1-h), B.kappa_star(r), B.eps_lock(r), B.vis_lock(r, 24)))
  hs = brentq(lambda h: B.eps_lock(R(h)), 0.3, 0.5, xtol=1e-9)
  print("ROOT h*=%.8f kappa*=%.8f vis=%.6f" % (hs, (1+hs)/(1-hs), B.vis_lock(R(hs), 26)))
