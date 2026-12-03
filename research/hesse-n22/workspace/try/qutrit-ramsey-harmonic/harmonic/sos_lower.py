"""Float numerics (Monte Carlo). Achievable values for sum-of-squares polynomial densities on bases:
w(U) = |<Psi, u1^{m1} (x) u2^{m2} (x) u3^{m3}>|^2 (flag degree m1+m2+m3), hard-max labels.
Train eigenvector on one Haar sample, report value on an independent sample (unbiased lower bound for the class).
Usage: sos_lower.py hesse|m63 v K"""
import sys, numpy as np
from common import *

def feats(U, ms):
    cols = [symvec(U[:, :, i], m) for i, m in enumerate(ms) if m > 0]
    f = cols[0]
    for cnext in cols[1:]:
        f = (f[:, :, None]*cnext[:, None, :]).reshape(len(f), -1)
    return f

def run(score, ms, K, rng, chunk=20000):
    def mats(K):
        Mm = Nn = 0
        for _ in range(K//chunk):
            U = haar_unitaries(chunk, rng); Fm = feats(U, ms); s = score(U)
            Mm = Mm+(Fm.conj().T*s)@Fm; Nn = Nn+Fm.conj().T@Fm
        return Mm/K, Nn/K
    M1, N1 = mats(K); M2, N2 = mats(K)
    ev, V = np.linalg.eigh(N1); keep = ev > 1e-6*ev.max()
    T = V[:, keep]/np.sqrt(ev[keep])
    e2, W2 = np.linalg.eigh(T.conj().T@M1@T)
    psi = T@W2[:, -1]
    val = (psi.conj()@M2@psi).real/(psi.conj()@N2@psi).real
    return e2[-1], val, keep.sum()

if __name__ == '__main__':
    which = sys.argv[1]; K = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    rng = np.random.default_rng(11)
    if which == 'hesse':
        rays, c, A = hesse_tuple()
        score = lambda U: (abs(np.einsum('nji,aj->nia', U, rays.conj()))**2).max(-1).sum(-1)
        conv = lambda m: (m-1)/2; lab = 'threshold v'
    else:
        rays, c, A = m63_tuple(); v = float(sys.argv[2]); t = (1-v)/3
        score = lambda U: phi(np.swapaxes(U, 1, 2), A, t).sum(-1)
        conv = lambda m: m; lab = f'E sum phi at v={v}'
    for ms in [(1,0,0),(2,0,0),(1,1,0),(3,0,0),(2,1,0),(1,1,1),(4,0,0),(2,2,0),(2,1,1),(3,1,0),(3,2,0),(3,3,0),(2,2,2),(4,2,0),(4,4,0),(5,5,0),(6,6,0)]:
        tr, te, rk = run(score, ms, K, rng)
        print(f'm={ms} flagdeg={sum(ms)} dim={rk}: train {lab} {conv(tr):.5f}  independent-sample {conv(te):.5f}', flush=True)
