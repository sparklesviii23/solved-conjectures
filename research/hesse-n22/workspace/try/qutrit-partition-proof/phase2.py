"""Phase 2 numbers (floating point): how far the operator-norm route is from rho <= 1."""
import json, gzip
import numpy as np
from phase1 import *
def sector_eigs(eta):
    a, b = 1-2*eta/3, eta/3
    return dict(offdiag=[1/(a*b), (b+2*a)/(3*a*b*b)], diag_trivial=(2/a**2+1/b**2)/3, diag_sign=1/b**2)
def numeric_BT(eta):
    a, b = 1-2*eta/3, eta/3
    G = [np.diag([1/a if p == i else 1/b for p in range(3)]) for i in range(3)]
    # basis of S_T: triples of traceless Hermitian matrices with zero sum, coordinates (H_0, H_1), H_2 = -H_0-H_1
    def form(c):
        H = [mats(c[:8]), mats(c[8:])]; H.append(-H[0]-H[1])
        return sum(np.trace(h @ g @ h @ g).real for h, g in zip(H, G)), sum(np.trace(h @ h).real for h in H)
    M = np.zeros((16, 16)); N = np.zeros((16, 16)); E = np.eye(16)
    for i in range(16):
        for j in range(16):
            p = form(E[i]+E[j]); m_ = form(E[i]-E[j])
            M[i, j] = (p[0]-m_[0])/4; N[i, j] = (p[1]-m_[1])/4
    w = np.linalg.eigvals(np.linalg.solve(N, M)).real
    return np.sort(w)
def diagnostics(R, eta=0.2, alpha=1.0):
    m, D = marginals(R, alpha); keep = m > 1e-13; t = TR[keep]; mk = m[keep]
    M = np.zeros((9, 9))
    for i in range(3):
        for j in range(3): np.add.at(M, (t[:, i], t[:, j]), mk)
    Lsc = np.eye(9) - M/3
    lam = np.linalg.eigvalsh(Lsc)
    rho, mineig, dl = one_step(R, alpha, eta, "polar")
    return dict(fiedler=float(lam[1]), pinned_inv=float(np.linalg.norm(np.linalg.inv(Lsc[:8, :8]), 2)), rho=rho, min_eig=mineig, delta=dl,
                min_mass=float(mk.min()), ntriples=int(keep.sum()))
if __name__ == "__main__":
    for eta in (0.2, 0.15):
        print("eta", eta, "closed form", sector_eigs(eta)); print("   numeric B_T spectrum", np.round(numeric_BT(eta), 4))
    cases, allr = load_cases()
    pick = {"hesse": allr[("scout", "hesse")] if ("scout", "hesse") in allr else allr[("descent", "hesse")]}
    rows = []
    with gzip.open(lemma/'search'/'descent.jsonl.gz', 'rt') as lines:
        for line in lines:
            z = json.loads(line); x = np.array(z['rays']); rows.append((z['v'], z['name'], x[..., 0]+1j*x[..., 1]))
    rows.sort(key=lambda r: r[0]); pick["lowest fixed-law frame v=%.6f" % rows[0][0]] = rows[0][2]
    for name, R in cases:
        if "reducible-best" in name or "near-coplanar-040" in name or "joined" in name: pick[name] = R
    for name, R in pick.items():
        d = diagnostics(R); print(name, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in d.items()})
