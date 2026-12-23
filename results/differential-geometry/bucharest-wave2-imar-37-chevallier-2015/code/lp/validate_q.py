# Validate an LP solution q (cells on the B_d fundamental domain) on fresh directions with fresh Monte Carlo:
# margin(u) = |S^{d-2}| * avg_{u^perp} q  -  A_Q(u) * int_S rho_Q q     (|Q| = 1; want > 0 for all u)
import numpy as np, sys
from scipy import special
from scipy.spatial import cKDTree
exec(open('cube_lp.py').read().split("centers = fold")[0].replace("d = int(sys.argv[1])", "d = int(sys.argv[1]); _=0"))
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 7)
D = np.load(f'cube_q_d{d}.npy'); centers, q = D[:, :d], D[:, d]; tree = cKDTree(centers)
S1 = 2*np.pi**(d/2)/special.gamma(d/2); S2 = 2*np.pi**((d-1)/2)/special.gamma((d-1)/2)
Th = sph(2000000); rho = 1/(2*np.abs(Th).max(1)); qv = q[tree.query(fold(Th))[1]]
W = S1*np.mean(rho*qv)
NU = int(sys.argv[2]); MC = 100000
worst = []
U = fold(sph(NU))
spec = []
for k in range(1, d+1):
    v = np.zeros(d); v[:k] = 1/np.sqrt(k); spec.append(v)
U = np.vstack([np.array(spec), U])
for u in U:
    X = rng.standard_normal((MC, d)); X -= np.outer(X@u, u); X /= np.linalg.norm(X, axis=1, keepdims=True)
    Rq = S2*np.mean(q[tree.query(fold(X))[1]])
    worst.append(Rq - A_cube(u)*W)
worst = np.array(worst)
print(f'd={d}: int rho q = {W:.4f}; margin over {len(U)} fresh dirs: min {worst.min():.4f} at {np.round(U[worst.argmin()],3)}, special dirs min {worst[:d].min():.4f}')
