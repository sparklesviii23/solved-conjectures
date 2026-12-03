"""Phase 1 diagnostic (floating point): one affine-scaling step from Q = (1-eta) base + eta I/3
under partition weights prod D_T^alpha. rho <= 1 means the single step is positive."""
import gzip, json, sys
from itertools import combinations
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent
lemma = here.parent / "qutrit-partition-lemma"
TR = np.array(list(combinations(range(9), 3)))
TI = {tuple(t): i for i, t in enumerate(TR)}
PART = []
for t in TR:
    if t[0] != 0: continue
    comp = sorted(set(range(9)) - set(t))
    for pair in combinations(comp[1:], 2):
        u = (comp[0], *pair); v = tuple(sorted(set(comp) - set(u)))
        PART.append((TI[tuple(t)], TI[u], TI[v]))
PART = np.array(PART)
BASIS = np.zeros((8, 3, 3), complex)
BASIS[0] = np.diag([1, -1, 0]) / np.sqrt(2); BASIS[1] = np.diag([1, 1, -2]) / np.sqrt(6)
for k, (i, j) in enumerate(combinations(range(3), 2)):
    BASIS[2+2*k, i, j] = BASIS[2+2*k, j, i] = 1/np.sqrt(2)
    BASIS[3+2*k, i, j] = 1j/np.sqrt(2); BASIS[3+2*k, j, i] = -1j/np.sqrt(2)
coords = lambda M: np.einsum("...ij,kji->...k", M, BASIS).real
mats = lambda c: np.einsum("...k,kij->...ij", c, BASIS)
W = np.exp(2j*np.pi/3)

def marginals(R, alpha):
    D = abs(np.linalg.det(R[TR]))**2
    w = np.prod(D[PART], axis=1)**alpha
    m = np.zeros(84); np.add.at(m, PART.ravel(), np.repeat(w/w.sum(), 3))
    return m, D

def base_blocks(R, kind):
    X = R[TR]                                   # (84,3,3) rows are rays
    if kind == "polar":
        u, _, v = np.linalg.svd(X.transpose(0, 2, 1)); z = (u @ v).transpose(0, 2, 1)
    else:                                        # clock eigenbasis, columns matched to rays by best overlap
        P = X[..., :, None] * X[..., None, :].conj()
        C = P[:, 0] + W**2*P[:, 1] + W*P[:, 2]
        u, s, v = np.linalg.svd(C); U = u @ v
        z = np.zeros_like(X)
        for t in range(84):
            ev, V = np.linalg.eig(U[t]); Qm, _ = np.linalg.qr(V)
            ov = abs(X[t].conj() @ Qm)**2         # ray i with column c
            best = max(((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)), key=lambda p: min(ov[i, p[i]] for i in range(3)))
            z[t] = Qm[:, list(best)].T
    return z[..., :, None] * z[..., None, :].conj()

def one_step(R, alpha=1.0, eta=0.15, kind="polar", v=0.75):
    """Returns rho, min eigenvalue of Q+D, baseline marginal error norm."""
    m, D = marginals(R, alpha)
    keep = m > 1e-13
    t = TR[keep]; mk = m[keep]
    Q = ((1-eta)*base_blocks(R, kind) + eta*np.eye(3)/3)[keep]
    eig, V = np.linalg.eigh(Q)
    g = (V/eig[..., None, :]) @ V.swapaxes(-1, -2).conj()
    hess = np.einsum('tijb,abc->tiajc', g, BASIS, optimize=True) @ g[:, :, None]
    K = np.linalg.inv(np.einsum('tiajk,bkj->tiab', hess, BASIS, optimize=True).real)
    S = np.linalg.inv(K.sum(axis=1))
    C = -(K[:, :, None] @ S[:, None, None] @ K[:, None, :])
    for i in range(3): C[:, i, i] += K[:, i]
    L = np.zeros((9, 9, 8, 8))
    for i in range(3):
        for j in range(3): np.add.at(L, (t[:, i], t[:, j]), mk[:, None, None]*C[:, i, j])
    gL = L.transpose(0, 2, 1, 3).reshape(72, 72)
    P = R[:, :, None] * R[:, None, :].conj()
    init = np.zeros((9, 8))
    for j in range(3): np.add.at(init, t[:, j], mk[:, None]*coords(Q[:, j]))
    delta = v*coords(P) - init
    Y = np.zeros((9, 8))
    Y[:8] = np.linalg.solve(gL[:64, :64], delta[:8].ravel()).reshape(8, 8)
    H = mats(np.einsum('tijab,tjb->tia', C, Y[t]))
    ri = (V/np.sqrt(eig[..., None, :])) @ V.swapaxes(-1, -2).conj()
    rho = -np.linalg.eigvalsh(ri @ H @ ri).min()
    return float(rho), float(np.linalg.eigvalsh(Q+H).min()), float(np.linalg.norm(delta, axis=1).max())

def load_cases():
    tested = json.loads(gzip.decompress((lemma/'metric'/'damped-scout.json.gz').read_bytes()))
    hard = {(r['kind'], r['name']) for r in tested if len(r['steps']) >= 1}
    allr = {}
    for kind in ('scout', 'descent'):
        with gzip.open(lemma/'search'/f'{kind}.jsonl.gz', 'rt') as lines:
            for line in lines:
                z = json.loads(line); x = np.array(z['rays']); allr[kind, z['name']] = x[..., 0] + 1j*x[..., 1]
    cases = [("hard:%s:%s" % k, allr[k]) for k in sorted(hard)]
    for r in json.loads(gzip.decompress((lemma/'metric'/'two-step-attacks.json.gz').read_bytes())):
        x = np.array(r['rays']); cases.append(("attack:%s" % r['name'], x[..., 0] + 1j*x[..., 1]))
    return cases, allr

if __name__ == "__main__":
    cases, allr = load_cases()
    print("cases", len(cases), "all saved frames", len(allr))
    rows = []
    for kind in ("polar", "clock"):
        for alpha in (1, 1.5, 2, 3):
            for eta in (0.10, 0.15, 0.20, 0.25, 0.30):
                rhos = []
                for name, R in cases:
                    try: rhos.append(one_step(R, alpha, eta, kind)[0])
                    except Exception: rhos.append(np.inf)
                rhos = np.array(rhos)
                rows.append((kind, alpha, eta, int((rhos <= 1).sum()), float(rhos.max()), float(np.median(rhos))))
                print("%-5s alpha %-3s eta %.2f  pass %2d/%d  max rho %8.3f  median %.3f" % (kind, alpha, eta, rows[-1][3], len(cases), rows[-1][4], rows[-1][5]), flush=True)
    json.dump(rows, open(here/"phase1_grid.json", "w"))
