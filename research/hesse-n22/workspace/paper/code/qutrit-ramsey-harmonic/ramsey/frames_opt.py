"""Float optimisation over equal-weight tight frames (9 rays in C^3).
mode minF   : minimise F = max_triple min_i d_i^2 (how robustly can the triple test fail?)
mode far    : maximise an 'anti-SIC' functional subject to F <= 11/12 - margin."""
import sys, json, numpy as np
from scipy.optimize import minimize
from framelib import *
mode = sys.argv[1]; seed = int(sys.argv[2]); nstart = int(sys.argv[3])
rng = np.random.default_rng(seed)
TEMP = 0.002; MARG = 0.003

def unpack(p):
    Z = p[:27].reshape(9, 3)+1j*p[27:].reshape(9, 3)
    return Z/np.linalg.norm(Z, axis=1, keepdims=True)
def softF(V):
    s = triple_scores(V); m = s.max(); return m+TEMP*np.log(np.exp((s-m)/TEMP).sum())
def tpen(V): return (np.abs(V.conj().T@V-3*np.eye(3))**2).sum()

def obj(p, mu, kind):
    V = unpack(p); f = softF(V); pen = mu*tpen(V)
    if kind == 'minF': return f+pen
    x = xmat(V)[PAIRS[:, 0], PAIRS[:, 1]]
    hinge = 2e3*max(0.0, f-(C-MARG))**2
    if kind == 'xmax': g = -(0.02*np.log(np.exp(x/0.02).sum()))
    elif kind == 'xstd': g = -x.std()
    elif kind == 'blue': g = -np.sum(1/(1+np.exp((np.sqrt(x+1e-12)-T0+0.01)/0.01)))/20  # count blue edges
    elif kind == 'xmin': g = (-0.02*np.log(np.exp(-x/0.02).sum()))
    return g+hinge+pen

def run(kind, V0):
    p = np.concatenate([V0.real.ravel(), V0.imag.ravel()])
    for mu in (10, 100, 1000):
        r = minimize(obj, p, args=(mu, kind), method='L-BFGS-B', options=dict(maxiter=400, maxfun=40000)); p = r.x
    V = tighten(unpack(p)); return V

res = []
kinds = ['minF'] if mode == 'minF' else ['xmax', 'xstd', 'blue', 'xmin']
for kind in kinds:
    for n in range(nstart):
        V0 = random_tight(rng)
        if mode == 'minF' and n % 3 == 0: V0 = tighten(hesse()+0.3*(rng.normal(size=(9, 3))+1j*rng.normal(size=(9, 3))))
        V = run(kind, V0); D = describe(V); D['kind'] = kind
        D['rays'] = [[[float(z.real), float(z.imag)] for z in row] for row in V]
        res.append(D)
        print(kind, n, "F=%.5f res=%.1e blue_e=%d tri=%d xmin=%.4f xmax=%.4f xstd=%.4f" % (D['F'], D['res'], D['blue_edges'], D['blue_tri'], D['xmin'], D['xmax'], D['xstd']), flush=True)
json.dump(res, open("opt_%s_%d.json" % (mode, seed), "w"))
