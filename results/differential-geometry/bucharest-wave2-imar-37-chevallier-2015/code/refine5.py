# Refine: L = fixed simplex, K = conv(m points, barycentric softmax), alpha free in (0.05,0.45). Maximise min_u beta/alpha-1.
import numpy as np, sys
from scipy.special import softmax
from caps3 import tets, level, cap, fib
src = sys.argv[1]; m = int(sys.argv[2]); seed = int(sys.argv[3]); rng = np.random.default_rng(seed)
p0 = np.load(src); nL = 4
Lsrc = p0[:12].reshape(4,3)
L = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
Wsrc = softmax(p0[12:].reshape(-1,4), axis=1)
alpha0 = float(sys.argv[4])
def decode(q):
    W = softmax(q[:-1].reshape(m,4), axis=1); a = 0.05 + 0.4/(1+np.exp(-q[-1])); return W@L, a, W
U = fib(1500)
def score(q, U=U, it=40):
    K, a, W = decode(q)
    try: TK,vK = tets(K)
    except Exception: return -9
    TL,vL = tets(L)
    tL = level(TL,vL,U,a,it); return (cap(TK,vK,U,tL)/a - 1).min()
lw = np.log(np.maximum(Wsrc,1e-12)); lw = np.r_[lw, np.zeros((m-len(lw),4))+rng.normal(0,1,(m-len(lw),4))] if m>len(lw) else lw[:m]
q = np.r_[lw.ravel(), np.log((alpha0-0.05)/(0.45-alpha0))]
s = score(q); sig = 0.2; print('start', s, flush=True)
for it in range(int(sys.argv[5])):
    qq = q + sig*rng.normal(size=q.size)*(rng.random(q.size)<0.3)
    sq = score(qq)
    if sq > s: q, s = qq, sq; sig *= 1.2
    else: sig *= 0.993
    sig = min(max(sig, 0.002), 1)
    if it % 300 == 0:
        print(it, round(s,6), 'alpha', round(decode(q)[1],4), flush=True); np.save(f'refine5_{seed}.npy', q)
np.save(f'refine5_{seed}.npy', q)
print('final coarse', s, 'fine', score(q, fib(20000), 55), 'alpha', decode(q)[1])
