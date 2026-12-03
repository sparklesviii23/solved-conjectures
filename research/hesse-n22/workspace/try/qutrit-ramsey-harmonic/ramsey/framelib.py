"""Shared float helpers: tight frames of 9 rays in C^3, blue graph, polar triple scores."""
import itertools, json, numpy as np
T0 = (np.sqrt(88)-1)/24
C = 11/12
TRI = np.array(list(itertools.combinations(range(9), 3)))
PAIRS = np.array(list(itertools.combinations(range(9), 2)))

def tighten(V, it=3000, tol=1e-14):
    V = V/np.linalg.norm(V, axis=1, keepdims=True)
    for _ in range(it):
        U, s, Wh = np.linalg.svd(V, full_matrices=False)
        if np.abs(s-np.sqrt(3)).max() < tol: break
        V = np.sqrt(3)*U@Wh
        V = V/np.linalg.norm(V, axis=1, keepdims=True)
    return V

def residual(V):
    return np.abs(V.conj().T@V-3*np.eye(3)).max()+np.abs(np.linalg.norm(V, axis=1)-1).max()

def gram(V): return V.conj()@V.T          # g_ij = <psi_i, psi_j>, rows are rays
def xmat(V): return np.abs(gram(V))**2

def triple_scores(V):
    """min_i d_i^2 for each of the 84 triples (actual Bargmann phase)."""
    G = gram(V); G3 = G[TRI[:, :, None], TRI[:, None, :]]
    w, U = np.linalg.eigh(G3); w = np.sqrt(np.clip(w, 0, None))
    d = np.real(np.einsum('tik,tk,tik->ti', U, w, U.conj()))
    return (d**2).min(axis=1)

def F(V): return triple_scores(V).max()

def blue(V, thr=T0):
    A = np.abs(gram(V)) <= thr; np.fill_diagonal(A, False); return A

def blue_stats(V, thr=T0):
    A = blue(V, thr)
    ne = int(A.sum()//2)
    nt = int(sum(A[i, j] and A[j, k] and A[i, k] for i, j, k in TRI))
    return ne, nt

def hesse():
    w = np.exp(2j*np.pi/3); out = []
    for s in range(3):
        for k in range(3):
            v = np.roll(np.array([0, 1, -w**k]), s); out.append(v/np.sqrt(2))
    return np.array(out)

def load_json(path):
    d = json.load(open(path)); r = np.array(d['rays'], float)
    return r[..., 0]+1j*r[..., 1], d

def random_tight(rng):
    Z = rng.normal(size=(9, 3))+1j*rng.normal(size=(9, 3))
    return tighten(Z)

def describe(V):
    x = xmat(V)[PAIRS[:, 0], PAIRS[:, 1]]
    ne, nt = blue_stats(V)
    return dict(res=float(residual(V)), F=float(F(V)), blue_edges=ne, blue_tri=nt,
                xmin=float(x.min()), xmax=float(x.max()), xstd=float(x.std()),
                x_sorted=[round(float(v), 4) for v in np.sort(x)])
