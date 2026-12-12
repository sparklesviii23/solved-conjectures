"""Generator from qutrit-cyclic-atlas/modal/expand_atlas_cpu.py."""
import numpy as np, math
from itertools import combinations
W = np.exp(2j*np.pi/3)
def hesse_rows():
    f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
ZONES = ["near_hesse_D", "hostile_four", "near_collision", "skewed", "n8", "low_margin", "random"]
T0 = (math.sqrt(88) - 1)/24


def _iso_rows(X):
    w, V = np.linalg.eigh(X.conj().T @ X)
    return X @ (V*w**-.5) @ V.conj().T


def make_frame(zone, seed):
    """Returns isometry rows Y (n,3): effects |y_i><y_i| sum to I; rays are the normalised rows."""
    rng = np.random.default_rng(seed); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    H = hesse_rows()
    for _ in range(200):
        if zone == "near_hesse_D": X = H + rng.uniform(0.02, 0.12)*g(9, 3)
        elif zone == "hostile_four":
            t = rng.uniform(0, 2*np.pi/9); f = np.array([0, 1, -np.exp(1j*t)])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
            X = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)]) + rng.uniform(0.0, 0.15)*g(9, 3)
        elif zone == "near_collision":
            k = rng.integers(5, 8); c = g(k, 3); X = c[np.r_[np.arange(k), rng.integers(0, k, 9-k)]] + rng.uniform(0.005, 0.08)*g(9, 3)
        elif zone == "skewed": X = g(9, 3)*np.where(rng.random((9, 1)) < 0.4, rng.uniform(0.03, 0.2), 1.0)
        elif zone == "n8": X = g(8, 3)
        elif zone == "low_margin": X = H*rng.uniform(0.7, 1.3, size=(9, 1)) + rng.uniform(0.05, 0.25)*g(9, 3)
        else: X = g(9, 3)
        Y = _iso_rows(X)
        if np.linalg.norm(Y, axis=1).min() < 1e-4: continue
        if zone == "near_hesse_D":
            R = Y/np.linalg.norm(Y, axis=1)[:, None]; D = (abs(np.linalg.det(R[np.array(list(combinations(range(9), 3)))]))**2).max()
            if not 0.38 <= D <= 0.44: continue
        return Y
    return Y
