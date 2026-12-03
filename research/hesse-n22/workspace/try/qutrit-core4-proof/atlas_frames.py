"""Regenerates the atlas frames (the parquet stores ids only). make_frame and the seed plan are copied from
../qutrit-cyclic-atlas/modal/expand_atlas_cpu.py; frame ids are read from ../qutrit-cyclic-atlas/data/atlas_10k.csv."""
import csv
from itertools import combinations
import numpy as np
W = np.exp(2j*np.pi/3)
ZONES = ["near_hesse_D", "hostile_four", "near_collision", "skewed", "n8", "low_margin", "random"]
def hesse_rows():
    f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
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
def atlas(path="../qutrit-cyclic-atlas/data/atlas_10k.csv", seed=20261201):
    """yields (frame_id, zone, Y, v_true from the csv)."""
    for r in csv.DictReader(open(path)):
        z = ZONES.index(r["zone"]); k = int(r["frame_id"].split("-")[1]); yield r["frame_id"], r["zone"], make_frame(r["zone"], seed + 100000*z + k), float(r["v_true"]), float(r["triple_det_max"])
def subsets7(Y, cap=2.0):
    """seven-subsets (complement of a pair, or of one ray if n = 8) whose inherited-weight frame operator has condition number <= cap."""
    n = len(Y); out = []
    for drop in combinations(range(n), n - 7):
        keep = [i for i in range(n) if i not in drop]; ev = np.linalg.eigvalsh(Y[keep].conj().T @ Y[keep])
        if ev[0] > 1e-9 and ev[-1]/ev[0] <= cap: out.append((ev[-1]/ev[0], keep))
    return sorted(out)
if __name__ == "__main__":
    # check the regeneration against a stored geometric column
    bad = 0; cnt = 0; ns = []
    for i, (fid, zone, Y, v, dmax) in enumerate(atlas()):
        if i % 97: continue
        R = Y/np.linalg.norm(Y, axis=1)[:, None]; D = (abs(np.linalg.det(R[np.array(list(combinations(range(len(R)), 3)))]))**2).max(); cnt += 1; bad += abs(D - dmax) > 1e-9; ns.append(len(subsets7(Y)))
    print("regeneration check on %d frames: %d mismatches of triple_det_max; kappa<=2 seven-subsets per frame: min %d mean %.1f max %d" % (cnt, bad, min(ns), np.mean(ns), max(ns)))
