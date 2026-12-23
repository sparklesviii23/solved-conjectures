# Non-symmetric search in R^3: L = conv(nL points), K = conv(m points), each a convex combination of L's vertices.
# maximise  min_u [ beta(u) - alpha ],  beta(u) = |K ∩ {<x,u> >= t_L(u)}|/|K|.
import numpy as np, sys
from scipy.special import softmax
from caps3 import tets, level, cap, fib
ALPHA = float(sys.argv[5]); nL = int(sys.argv[1]); m = int(sys.argv[2]); seed = int(sys.argv[3]); rng = np.random.default_rng(seed)
U = fib(600)
def decode(p):
    L = p[:3*nL].reshape(nL,3)
    W = softmax(p[3*nL:3*nL+m*nL].reshape(m,nL)*1.0, axis=1)
    alpha = ALPHA
    return L, W@L, alpha
def score(p, U=U):
    L, K, a = decode(p)
    try:
        TL,vL = tets(L); TK,vK = tets(K)
    except Exception: return -1, None
    if vK.sum() < 1e-6*vL.sum(): return -1, None
    tL = level(TL,vL,U,a,40); mg = cap(TK,vK,U,tL)/a - 1
    return mg.min(), mg
best_overall = -1
for restart in range(int(sys.argv[4]) if len(sys.argv)>4 else 6):
    if nL == 4: L0 = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
    else: L0 = rng.normal(size=(nL,3))
    p = np.r_[L0.ravel()+0.1*rng.normal(size=3*nL), rng.normal(0,2,m*nL), rng.normal(1,1)]
    s, _ = score(p); sig = 0.3
    for it in range(2500):
        q = p + sig*rng.normal(size=p.size)*(rng.random(p.size)<0.3)
        sq, _ = score(q)
        if sq > s: p, s = q, sq; sig *= 1.15
        else: sig *= 0.985
        sig = max(sig, 0.01)
        if it % 500 == 0: print(restart, it, round(s,5), 'alpha', round(decode(p)[2],4), flush=True)
    # verify on finer grid
    sf, _ = score(p, fib(6000))
    print('restart', restart, 'coarse', round(s,6), 'fine', round(sf,6), 'alpha', decode(p)[2], flush=True)
    if sf > best_overall: best_overall = sf; np.save(f'search3_best_{nL}_{m}_{seed}_{ALPHA}.npy', p)
print('BEST', best_overall)
