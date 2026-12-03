"""Is Hesse a strict local minimum of the fixed-law visibility under prod D_T^alpha? Floating point.
Scans random tangent directions and the phased SIC family."""
import sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
sys.argv = [sys.argv[0], "0", "2"]
from d2_floor import retract, value
W = np.exp(2j*np.pi/3)
def sic(t):
    f = np.array([0, 1, -np.exp(1j*t)])/np.sqrt(2); X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
H = sic(0.0); VH = (1+4*np.cos(np.pi/9))/6
def along(G, eps, alpha):
    R = retract(H + eps*G)
    return np.nan if R is None else value(R, alpha)
def job(seed):
    rng = np.random.default_rng(seed); G = rng.normal(size=(9, 3)) + 1j*rng.normal(size=(9, 3)); G /= np.linalg.norm(G)
    return [[along(G, e, a) for e in (0.01, 0.02, 0.04, 0.08)] for a in (1, 2)]
if __name__ == "__main__":
    from multiprocessing import Pool
    print("Hesse value: alpha=1", value(H, 1), "alpha=2", value(H, 2), "exact", VH)
    print("phased SIC family, t: v(alpha=1), v(alpha=2)")
    for t in (0.0, 0.01, 0.02, 0.05, 0.1, 0.2, np.pi/9):
        print("  t=%.4f  %.7f  %.7f" % (t, value(sic(t), 1), value(sic(t), 2)))
    with Pool(8) as p: out = np.array(p.map(job, range(160)))
    eps = np.array([0.01, 0.02, 0.04, 0.08])
    for ai, a in enumerate((1, 2)):
        d = out[:, ai, :] - VH
        print("alpha", a)
        for k, e in enumerate(eps):
            col = d[:, k]; col = col[np.isfinite(col)]
            print("  eps %.2f  min dv %+.3e  median %+.3e  max %+.3e  negative: %d/%d   min dv/eps %+.4f  min dv/eps^2 %+.3f" % (e, col.min(), np.median(col), col.max(), int((col < -2e-7).sum()), len(col), col.min()/e, col.min()/e**2))
    np.save("hesse_local_scan.npy", out)
