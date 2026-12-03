"""Key A (floating point): bias at the optimum, and the zero-bias lock, with unrestricted bases."""
import json
from pathlib import Path
import numpy as np
from lock import *
root = Path(__file__).resolve().parents[1]; T3 = (1+4*np.cos(np.pi/9))/6
def unit(Y): return Y/np.linalg.norm(Y, axis=1)[:, None]
def frames():
    out = {"Hesse": hesse()}
    nz = root/"qutrit-three-quarters-nullstellensatz"
    out["relabel_low_frame"] = unit(np.load(nz/"relabel_low_frame.npy"))
    out["0.74725 frame"] = unit(np.load(nz/"leakage_low_frame.npy"))
    out["two-pair record"] = unit(np.load(root/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy"))
    x = np.load(root/"qutrit-clock-84-test"/"reducible-limit"/"coupled_best_coupled_0.npy")
    rng = np.random.default_rng(11)
    for k in range(2):
        G = rng.normal(size=(9, 3)) + 1j*rng.normal(size=(9, 3)); w, V = np.linalg.eigh(G.conj().T @ G)
        out["random cone %d" % k] = unit(G @ (V*w**-.5) @ V.conj().T)
    return out
if __name__ == "__main__":
    free, zb = Lock(9), Lock(9, zero_bias=True); rows = {}
    for name, R in frames().items():
        v, x = free.best(R); v0, x0 = zb.best(R); st = free.stats(x); st0 = zb.stats(x0)
        act = [s for s in st if s[0] > 1e-4]; act0 = [s for s in st0 if s[0] > 1e-4]
        print("%-20s lock value %.5f | zero-bias %.5f | active labels %d / %d" % (name, v, v0, len(act), len(act0)))
        print("    free optimum: t_i    ", np.round([s[0] for s in st], 3).tolist())
        print("                  s_i    ", np.round([s[1] for s in st], 4).tolist())
        print("                  |b_i|  ", np.round([s[2] for s in st], 4).tolist())
        print("    zero-bias:    t_i    ", np.round([s[0] for s in st0], 3).tolist())
        print("                  s_i    ", np.round([s[1] for s in st0], 4).tolist(), flush=True)
        rows[name] = dict(lock=v, zero_bias=v0, free=[list(map(float, s)) for s in st], zb=[list(map(float, s)) for s in st0])
    json.dump(rows, open("keyA.json", "w"))
