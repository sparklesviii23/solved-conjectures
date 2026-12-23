# Non-symmetric R^3 search, continuous objective: min_u (t_K(u)-t_L(u))/width_L(u)  (>0 <=> counterexample)
import numpy as np, sys
from scipy.special import softmax
from caps3 import tets, level, cap, fib
nL, m, seed, nrest, ALPHA = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); VCAP = float(sys.argv[6])
rng = np.random.default_rng(seed); U = fib(500)
LREG = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
def iso(P):
    # affine-normalise vertex set to isotropic position (grid artefacts otherwise exploit thin L)
    c = P.mean(0); C = np.cov((P-c).T) + 1e-12*np.eye(3); w, V = np.linalg.eigh(C)
    return (P-c)@V@np.diag(w**-0.5)@V.T
def decode(p):
    L = LREG if nL == 4 else iso(p[:3*nL].reshape(nL,3)); W = softmax(p[3*nL:].reshape(m,nL), axis=1); return L, W@L
def score(p, U=U, it=35):
    L, K = decode(p)
    try: TL,vL = tets(L); TK,vK = tets(K)
    except Exception: return -9
    if vK.sum() < 1e-4*vL.sum(): return -9
    pen = 10*max(vK.sum()/vL.sum()-VCAP, 0)
    tL = level(TL,vL,U,ALPHA,it); tK = level(TK,vK,U,ALPHA,it)
    hL = L@U.T; w = hL.max(0)-hL.min(0)
    return ((tK-tL)/w).min() - pen
best = -9
for r in range(nrest):
    L0 = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float) if nL==4 else rng.normal(size=(nL,3))
    Wl = rng.normal(0,1,(m,nL)); 
    for i in range(min(m,nL)): Wl[i,i] += rng.uniform(0,5)
    p = np.r_[L0.ravel(), Wl.ravel()]; s = score(p); sig = 0.3
    for it in range(3000):
        q = p + sig*rng.normal(size=p.size)*(rng.random(p.size)<0.25)
        sq = score(q)
        if sq > s: p, s = q, sq; sig *= 1.2
        else: sig *= 0.99
        sig = min(max(sig, 0.003), 2)
    sf = score(p, fib(4000), 50)
    L, K = decode(p); TL,vL=tets(L); TK,vK=tets(K)
    print(f'restart {r} coarse {s:.6f} fine {sf:.6f} volK/volL {vK.sum()/vL.sum():.4f}', flush=True)
    if sf > best: best = sf; np.save(f's4_best_{nL}_{m}_{ALPHA}_{VCAP}.npy', p)
print('BEST', best)
