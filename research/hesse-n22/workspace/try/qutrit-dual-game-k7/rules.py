"""Tracks 1.2 and 2.1 (floating point). For each seven-ray set:
 - explicit libraries: 56 polar+pair; + tilted-pair bases; + anchored bases (u_0 = psi_i, Lowdin pair of the other two projected to the complement)
 - Y-adapted rules against the adversary: payoff at the 56-library saddle Y, at the unrestricted saddle Y, and the
   self-consistent adversary (iterate: add the rule's responses to the library, re-solve the adversary).
argv: which sets ('fail', 'hesse', or a kill json), [v] (default 0.75)."""
import sys, json
from itertools import combinations
import numpy as np
from lock import Lock, hesse, perp_basis
from kappa import kappa_star
from lib56 import bases56
from game import *
VT = float(sys.argv[2]) if len(sys.argv) > 2 else 0.75; TAU = (1 - VT)/3
def lowdin(M): w, V = np.linalg.eigh(M.conj().T @ M); return M @ (V*w**-.5) @ V.conj().T
def tilted_pairs(R, angles=(0.1, 0.2, 0.3, 0.45), phases=(1, 1j, -1, -1j)):
    out = []
    for i, j in combinations(range(len(R)), 2):
        n = np.cross(R[i], R[j]).conj(); nn = np.linalg.norm(n)
        if nn < 1e-9: continue
        n = n/nn; ph = np.vdot(R[i], R[j]); rj = R[j]*np.conj(ph)/abs(ph) if abs(ph) > 1e-12 else R[j]
        m = R[i] + rj; m = m/np.linalg.norm(m); mp = R[i] - rj; mp = mp/np.linalg.norm(mp)
        for th in angles:
            for p in phases:
                n2 = np.cos(th)*n + p*np.sin(th)*m; m2 = np.cos(th)*m - np.conj(p)*np.sin(th)*n
                out.append(np.c_[(m2 + mp)/np.sqrt(2), (m2 - mp)/np.sqrt(2), n2])
    return out
def anchored(R):
    out = []
    for T in combinations(range(len(R)), 3):
        for s in range(3):
            i, j, k = T[s], T[(s+1) % 3], T[(s+2) % 3]; V = perp_basis(R[i]); c = V.conj().T @ np.c_[R[j], R[k]]
            if abs(np.linalg.det(c)) < 1e-9: continue
            out.append(np.c_[R[i], V @ lowdin(c/np.linalg.norm(c, axis=0))])
    return out
def rule_bases(R, y, name, rng):
    Yh = lift(R, y); g = 2*TAU*y[:, 0]; out = []
    for T in combinations(range(len(R)), 3):
        if name == "A": U = rule_A(R, Yh, T); lab = T
        elif name == "J1": U = rule_J1(R, Yh, T); lab = T
        elif name == "C": l, U = best_triple(R, Yh, T, rng); lab = T
        else: l, U, lab = rule_B(R, Yh, T, plus=(name == "B+"))
        out.append((g[list(lab)].sum() - loss(U, Yh[list(lab)]), U))
    return out
def self_consistent(R, name, rng, iters=40, tol=1e-7):
    """Adversary iterates against the rule. Returns (final library value s, lowest rule payoff seen, iterations, converged)."""
    lib = [U for pay, U in rule_bases(R, np.tile([1/14, 0, 0, 0], (len(R), 1)), name, rng)]; low = 9.
    for it in range(iters):
        s, y = master(R, lib, TAU); rb = rule_bases(R, y, name, rng); top = max(p for p, U in rb); low = min(low, top)
        if top <= s + tol: return s, low, it, True
        lib += [U for p, U in rb if p > s + tol]
    return s, low, iters, False
def sets(which):
    if which == "hesse":
        H = hesse(); return [("Hesse 7-subset 0123456", H[:7]), ("Hesse 7-subset 0134578", H[[0, 1, 3, 4, 5, 7, 8]])]
    if which == "fail":
        rows = sorted(json.load(open("../qutrit-dstar-and-k7/lib56_adv_2.0.json")), key=lambda r: r["v"])[:4]
    else: rows = [r for r in json.load(open(which)) if r.get("v") is not None]
    out = []
    for r in rows:
        x = np.array(r["x"]); k = len(x)//6; R = (x[:3*k] + 1j*x[3*k:]).reshape(k, 3); out.append((r.get("name", "lib56 failing") + " %.5f" % r["v"], R/np.linalg.norm(R, axis=1)[:, None]))
    return out
if __name__ == "__main__":
    rng = np.random.default_rng(3); res = []
    for name, R in sets(sys.argv[1]):
        k = len(R); lib = bases56(R); vu = Lock(k).best(R, lo=0.5, hi=1.0, steps=16)[0]
        row = dict(name=name, kstar=float(kappa_star(R)[0]), unrestricted=float(vu), lib=float(value(R, lib)), lib_tilted_pairs=float(value(R, lib + tilted_pairs(R))), lib_anchored=float(value(R, lib + anchored(R))), anchored_only=float(value(R, anchored(R))))
        print("=== %s | kappa* %.4f | unrestricted %.5f" % (name, row["kstar"], vu)); print("   libraries: polar+pair %.5f | + tilted pairs %.5f | + anchored %.5f | anchored alone %.5f" % (row["lib"], row["lib_tilted_pairs"], row["lib_anchored"], row["anchored_only"]), flush=True)
        s56, y56 = master(R, lib, TAU); sU, topU, yU, _ = cg(R, TAU, lib, rng)
        for tag, y, s in (("saddle Y of the polar+pair library", y56, s56), ("saddle Y of the unrestricted game", yU, sU)):
            rp = rule_payoffs(R, y, TAU, rng); print("   v = %.2f, %s (game value %+.5f): best payoff  " % (VT, tag, s) + "  ".join("%s %+.5f" % (kk, rp[kk][0]) for kk in ("polar", "A", "B", "B+", "J1", "C")), flush=True)
            row[tag] = {kk: float(rp[kk][0]) for kk in rp}; row[tag]["game"] = float(s)
        for rn in ("A", "B", "B+", "J1", "C"):
            s, low, it, conv = self_consistent(R, rn, rng); row["sc_" + rn] = dict(s=float(s), low=float(low), it=it, conv=bool(conv))
            print("   self-consistent adversary vs rule %-2s: library value %+.5f, lowest rule payoff met %+.5f, %d iterations, %s -> %s" % (rn, s, low, it, "converged" if conv else "NOT converged", "rule LOSES" if low < -1e-6 else "rule not beaten"), flush=True)
        res.append(row)
    json.dump(res, open("rules_%s_%.2f.json" % (sys.argv[1].replace("/", "_").replace(".json", ""), VT), "w"))
