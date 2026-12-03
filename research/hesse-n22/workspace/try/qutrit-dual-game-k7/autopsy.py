"""Track 1 autopsy of the 56-basis failures (floating point)."""
import json, sys
from itertools import combinations
import numpy as np
from lock import Lock
from kappa import kappa_star
from lib56 import bases56
from game import *
np.set_printoptions(precision=3, suppress=True, linewidth=160)
rows = sorted(json.load(open("../qutrit-dstar-and-k7/lib56_adv_2.0.json")), key=lambda r: r["v"])[:4]; rng = np.random.default_rng(1); keep = []
for r in rows:
    x = np.array(r["x"]); R = (x[:21] + 1j*x[21:]).reshape(7, 3); R = R/np.linalg.norm(R, axis=1)[:, None]
    ks, w = kappa_star(R); w = 3*w/w.sum(); G = abs(R.conj() @ R.T)
    print("=== 56-basis value %.5f, kappa* %.4f" % (r["v"], ks)); print("kappa* weights (sum 3):", w); print("|Gram|:"); print(G)
    S = sum(wi*np.outer(a, a.conj()) for wi, a in zip(w, R)); print("eigenvalues of weighted frame operator:", np.linalg.eigvalsh(S))
    dets = sorted(((abs(np.linalg.det(R[list(T)]))**2, T) for T in combinations(range(7), 3)), reverse=True); print("largest triple determinants:", [(round(d, 3), T) for d, T in dets[:4]], " smallest:", [(round(d, 3), T) for d, T in dets[-3:]])
    L = Lock(7); vu, xs = L.best(R, lo=0.5, hi=1.0, steps=18); st = L.stats(xs); print("unrestricted lock %.5f ; per label t_i %s, s_i %s, |b_i| %s" % (vu, np.round([a[0] for a in st], 3), np.round([a[1] for a in st], 4), np.round([a[2] for a in st], 4)))
    lib = bases56(R); v56 = value(R, lib); print("56-basis value (this code) %.5f" % v56)
    # column generation just below the unrestricted optimum: recovers explicit optimal bases
    tau = (1 - (vu - 2e-4))/3; s, top, y, allb = cg(R, tau, lib, rng); vcg = value(R, allb); print("column generation at v = %.5f: %d bases, library value %+.2e, best response %+.2e ; value with generated bases %.5f" % (vu - 2e-4, len(allb), s, top, vcg))
    e, p, xx = primal(R, allb, (1 - (vcg - 1e-4))/3); act = [b for b in np.argsort(-p) if p[b] > 1e-4]; print("active bases at v = %.5f: %d (of which from the 56: %d)" % (vcg - 1e-4, len(act), sum(b < len(lib) for b in act)))
    for b in act[:14]:
        U = allb[b]; lab = [int(np.argmax(xx[b, a])) for a in range(3)]; pure = [xx[b, a, lab[a]]/max(p[b], 1e-12) for a in range(3)]
        fid = [abs(np.vdot(R[lab[a]], U[:, a]))**2 for a in range(3)]; desc = ""
        if len(set(lab)) == 3:
            P = polar(R[lab].T); dpol = max(1 - abs(np.vdot(P[:, a], U[:, a]))**2 for a in range(3)); desc = "polar-distance %.4f, triple det %.3f" % (dpol, abs(np.linalg.det(R[lab]))**2)
            # tilt structure: which column moved most from polar and into which other column
            C = abs(P.conj().T @ U)**2; desc += ", |<polar_a|u_b>|^2 off-diagonal max %.4f at (%d,%d)" % (max((C[a, c], a, c) for a in range(3) for c in range(3) if a != c))
        print("   weight %.4f %s labels %s label-purity %s fidelities %s %s" % (p[b], "LIB" if b < len(lib) else "NEW", lab, np.round(pure, 2), np.round(fid, 4), desc))
    keep.append(dict(v56=float(v56), unrestricted=float(vu), kstar=float(ks), nbases=len(allb), active=len(act), R_re=R.real.tolist(), R_im=R.imag.tolist(), bases_re=np.array(allb).real.tolist(), bases_im=np.array(allb).imag.tolist(), p=p.tolist()))
json.dump(keep, open("autopsy.json", "w"))
