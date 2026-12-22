"""Search for exponential maps Y = h exp(k.x), k complex, that give zero complete stress for every rotation (Theorem 3, part 2).
The stress comes from the energy tensors, not from formulas (6) and (7).  sigma = least singular value / |k|; zero means a solution."""
import numpy as np
from scipy.optimize import minimize
R = range(3); d = np.eye(3); e = np.zeros((3, 3, 3))
for p, s in (((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((2,1,0),-1),((1,0,2),-1)): e[p] = s
def tensors(lam, mu, b0, a):
    A = lam*np.einsum('iA,bB->iAbB', d, d)+mu*(np.einsum('ib,AB->iAbB', d, d)+np.einsum('iB,Ab->iAbB', d, d))
    B = 4*b0*(np.einsum('abC,AB->aAbBC', e, d)+np.einsum('AbC,aB->aAbBC', e, d)+np.einsum('aBC,Ab->aAbBC', e, d)+np.einsum('ABC,ab->aAbBC', e, d)); B = (B+B.transpose(0, 1, 2, 4, 3))/2
    sy = np.einsum('iq,jr,ks->ijkqrs', d, d, d); sy = (sy+sy.transpose(0, 2, 1, 3, 4, 5))/2               # projection on symmetric second gradients
    lap = np.einsum('iq,rs->iqrs', d, d); gd = np.einsum('is,qr->iqrs', d, d); gd = (gd+gd.transpose(0, 1, 3, 2))/2
    sw = sy.transpose(1, 0, 2, 3, 4, 5); q = lambda x, y: np.einsum('iabc,iqrs->abcqrs', x, y)
    C = a[0]*(q(lap, gd)+q(gd, lap))+2*a[1]*q(gd, gd)+2*a[2]*q(lap, lap)+2*a[3]*sy+2*a[4]*np.einsum('ijkabc,ijkqrs->abcqrs', sy, sw); return A, B, (C+C.transpose(3, 4, 5, 0, 1, 2))/2
def sigma(k, T):
    A, B, C = T; col = []
    for w in R:
        for h in R:
            u = np.cross(d[w], d[h]).astype(complex); g1 = np.einsum('b,B->bB', u, k); g2 = np.einsum('b,B,C->bBC', u, k, k)
            H = np.einsum('bBiAM,bB->iAM', B, g1)+np.einsum('iAMbBC,bBC->iAM', C, g2); col.append((w, h, np.einsum('iAbB,bB->iA', A, g1)+np.einsum('iAbBC,bBC->iA', B, g2)-H@k))
    m = np.zeros((27, 3), complex)
    for w, h, P in col: m[9*w:9*w+9, h] = P.ravel()
    return np.linalg.svd(m, compute_uv=False)[-1]/np.linalg.norm(k)
def least(T, rng, starts=14):
    f = lambda z: sigma(z[:3]+1j*z[3:], T); best = np.inf
    for _ in range(starts): best = min(best, minimize(f, rng.normal(size=6)*rng.choice([.3, 1, 3]), method='Nelder-Mead', options=dict(maxiter=700, xatol=1e-9, fatol=1e-12)).fun)
    return best
rng = np.random.default_rng(1); low = np.inf
for t in range(8):
    v = rng.normal(size=8); v[2] = np.sign(v[2])*max(abs(v[2]), .15)
    if t % 2: v[7] = 2*(v[5]+v[6])-v[3]/2                          # force c3 = c4
    low = min(low, least(tensors(v[0], 1+abs(v[1]), v[2], v[3:]), rng))
print(f'b0 != 0, 8 random materials of any sign, half with c3 = c4: least sigma {low:.3f}'); assert low > 1e-3
ex = least(tensors(1., 1., 0., (2, 10, 0, .5, 0)), rng); print(f'b0 = 0, c3 = c4 (the known exception): least sigma {ex:.1e}'); assert ex < 1e-6
