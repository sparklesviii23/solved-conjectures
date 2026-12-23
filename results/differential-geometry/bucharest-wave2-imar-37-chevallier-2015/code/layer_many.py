import numpy as np, itertools
from layer_lp import solve
rng = np.random.default_rng(3)
def iso(P):
    c = P.mean(0); C = np.cov((P-c).T); w, V = np.linalg.eigh(C); return (P-c)@V@np.diag(w**-0.5)@V.T
shapes = {
 'cube': np.array(list(itertools.product([-1,1],repeat=3)),float),
 'octa': np.array([p for p in itertools.product([-1,0,1],repeat=3) if sum(map(abs,p))==1],float),
 'triprism': np.array([[np.cos(a),np.sin(a),z] for a in 2*np.pi*np.arange(3)/3 for z in (-1,1)]),
 'sqpyr': np.array([[1,1,0],[1,-1,0],[-1,1,0],[-1,-1,0],[0,0,1.5]],float),
 'trunc_cone6': np.array([[r*np.cos(a),r*np.sin(a),z] for a in 2*np.pi*np.arange(6)/6 for (r,z) in ((1,0),(0.4,1))]),
 'needle_simplex': np.array([[0,0,0],[1,0,0],[0,1,0],[0.2,0.2,6]],float),
}
for k in range(8): shapes[f'rand{k}'] = iso(rng.normal(size=(rng.integers(5,10),3))*rng.uniform(.3,1.5,3))
for name, K in shapes.items():
    row = [round(solve(K, a, N=8, nU=1000, nsamp=10)[0],4) for a in (0.25, 0.4, 0.45)]
    print(name, row, flush=True)
