"""Stage 3 diagnostics (floating point): structure of the optimal blocks and witness under prod D_T^2,
and a frame-potential comparison."""
import json
import numpy as np
from common import *
from stage1_full import saved
def polar_blocks(R):
    X = R[TRIPLES]; u, _, v = np.linalg.svd(X.transpose(0, 2, 1)); z = (u @ v).transpose(0, 2, 1)
    return z[..., :, None] * z[..., None, :].conj()
def describe(name, R):
    r = value(R, 2.0, details=True)
    if r is None: print(name, "solver failed"); return
    m = r["masses"]; F = r["effects"]; Wt = r["witness"]; P = projectors(R)
    keep = m > 1e-4; X = F[keep]/m[keep][:, None, None, None]
    ev = np.linalg.eigvalsh(X)                      # (T,3 labels,3 eigenvalues)
    pol = polar_blocks(R)[keep]
    fid_polar = np.einsum("tiab,tiba->ti", X, pol).real
    fid_ray = np.einsum("tiab,tiba->ti", X, P[TRIPLES[keep]]).real
    w = np.repeat(m[keep], 3).reshape(-1, 3)
    Wc = Wt - Wt.mean(axis=0); Wc = Wc - np.trace(Wc, axis1=1, axis2=2)[:, None, None]*np.eye(3)/3
    Pc = P - np.eye(3)/3
    num = np.einsum("iab,iba->", Wc, Pc).real; cos = num/np.sqrt(np.einsum("iab,iba->", Wc, Wc).real*np.einsum("iab,iba->", Pc, Pc).real)
    wev = np.linalg.eigvalsh(Wc); wev = wev/np.abs(wev).max()
    G = abs(R.conj() @ R.T)**2
    print("%-26s v=%.6f  v-t3=%+.2e | block eig (mass-weighted mean) top %.3f mid %.3f low %.4f ; share of blocks with low<1e-3: %.2f | <F,polar> %.4f  <F,P_i> %.4f | witness cos to (P_i - I/3): %.4f, mean normalised W_i spectrum %s | frame potential %.4f"
          % (name, r["v"], r["v"]-T3, np.average(ev[..., 2], weights=w), np.average(ev[..., 1], weights=w), np.average(ev[..., 0], weights=w),
             np.average(ev[..., 0] < 1e-3, weights=w), np.average(fid_polar, weights=w), np.average(fid_ray, weights=w), cos, np.round(wev.mean(axis=0), 3).tolist(), (G**2).sum()))
if __name__ == "__main__":
    rng = np.random.default_rng(3); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    H = sic()
    frames = {"Hesse": H, "Hesse + 0.05 noise": retract(H + 0.05*g(9, 3)), "SIC t=pi/9": sic(np.pi/9),
              "two-pair record": np.load(here.parent/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy"),
              "reducible best (archive)": saved("reducible-best"), "joined 0.771": saved("joined-0.77128"),
              "random complex": retract(g(9, 3)), "random real": retract(rng.normal(size=(9, 3)) + 0j)}
    for k, R in frames.items(): describe(k, R)
    # frame potential against v - t3 on random frames and on Hesse neighbourhoods
    rows = []
    for k in range(240):
        scale = [0.02, 0.05, 0.1, 0.3, None][k % 5]
        R = retract(g(9, 3)) if scale is None else retract(H + scale*g(9, 3))
        v = value(R, 2.0)
        if np.isfinite(v): rows.append(((abs(R.conj() @ R.T)**4).sum() - 13.5, v - T3, scale))
    rows = np.array([(a, b) for a, b, _ in rows])
    ratio = rows[:, 1]/rows[:, 0]
    print("frame potential excess vs v - t3 on %d frames: min ratio %.4f, median %.4f, max %.4f; negative v - t3: %d" % (len(rows), ratio.min(), np.median(ratio), ratio.max(), int((rows[:, 1] < -1e-7).sum())))
    np.save("stage3_potential_scan.npy", rows)
