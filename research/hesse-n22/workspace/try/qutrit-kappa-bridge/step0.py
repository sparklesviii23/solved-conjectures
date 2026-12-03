"""Step 0 (floating point): kappa* and kappa_1 on known passing and failing subsets."""
import json
from itertools import combinations
import numpy as np
from lock import Lock, hesse
from kappa import kappa_star, kappa_one
H = hesse(); pts = [(a, b) for a in range(3) for b in range(3)]
line = lambda T: all(sum(pts[i][k] for i in T) % 3 == 0 for k in range(2))
good = [S for S in combinations(range(9), 4) if not any(line(T) for T in combinations(S, 3))]
bad = [S for S in combinations(range(9), 4) if any(line(T) for T in combinations(S, 3))]
for name, fam in (("Hesse passing 4-subsets (0.78148)", good), ("Hesse failing 4-subsets (0.69971)", bad)):
    ks = [kappa_star(H[list(S)])[0] for S in fam]; k1 = [kappa_one(H[list(S)]) for S in fam]
    print("%-36s count %3d  kappa* in [%.4f, %.4f]  kappa_1 in [%.4f, %.4f]" % (name, len(fam), min(ks), max(ks), min(k1), max(k1)))
L5 = Lock(5); rows = []
for S in combinations(range(9), 5):
    R = H[list(S)]; rows.append((round(kappa_star(R)[0], 4), round(kappa_one(R), 4), round(L5.best(R, lo=0.5, hi=1.0, steps=13)[0], 4), sum(line(T) for T in combinations(S, 3))))
cls = {}
for r in rows: cls.setdefault(r[3], []).append(r)
for nl, rs in sorted(cls.items()):
    print("Hesse 5-subsets with %d affine lines: count %3d  kappa* %s  kappa_1 %s  lock value %s" % (nl, len(rs), sorted({r[0] for r in rs}), sorted({r[1] for r in rs}), sorted({r[2] for r in rs})))
root = "../qutrit-four-label-theorem/"
reg = json.load(open(root + "region4.json")); L4 = Lock(4)
for r in reg[:2]:
    x = np.array(r["x"]); X = (x[:12] + 1j*x[12:]).reshape(4, 3); R = X/np.linalg.norm(X, axis=1)[:, None]
    print("failing 4-ray set (box %.2f/%.2f, value %.5f): kappa* %.4f  kappa_1 %.4f" % (r["t"], r["D"], L4.best(R, lo=0.3, hi=1, steps=14)[0], kappa_star(R)[0], kappa_one(R)))
D = np.load(root + "dodging_cone.npy")
for S in ((2, 3, 4, 8), (0, 4, 5, 6), (2, 4, 6, 8)):
    R = D[list(S)]; print("dodging cone subset %s (value %.5f): kappa* %.4f  kappa_1 %.4f" % (S, L4.best(R, lo=0.3, hi=1, steps=14)[0], kappa_star(R)[0], kappa_one(R)))
vals = [(kappa_star(D[list(S)])[0], L4.best(D[list(S)], lo=0.3, hi=1, steps=12)[0]) for S in combinations(range(9), 4)]
vals.sort(); print("dodging cone, 4-subsets sorted by kappa*: (kappa*, value) lowest 8:", [(round(a, 3), round(b, 3)) for a, b in vals[:8]])
print("  passing subsets: kappa* range [%.3f, %.3f]; failing subsets: kappa* range [%.3f, %.3f]" % (min(a for a, b in vals if b >= .75), max(a for a, b in vals if b >= .75), min(a for a, b in vals if b < .75), max(a for a, b in vals if b < .75 and np.isfinite(a))))
