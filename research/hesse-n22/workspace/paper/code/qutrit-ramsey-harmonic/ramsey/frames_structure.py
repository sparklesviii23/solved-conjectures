"""Float: structure of selected triple-test-failing (T-free) frames; larger random sample."""
import json, numpy as np
from framelib import *
def V_of(D): r = np.array(D['rays']); return r[..., 0]+1j*r[..., 1]
def structure(V, name):
    x = xmat(V); xs = np.sort(x[PAIRS[:, 0], PAIRS[:, 1]])
    # clusters: connected components of x>0.9
    lab = list(range(9))
    for i, j in PAIRS:
        if x[i, j] > 0.9:
            a, b = lab[i], lab[j]; lab = [a if l == b else l for l in lab]
    cl = sorted([lab.count(l) for l in set(lab)], reverse=True)
    A = blue(V); deg = sorted(A.sum(1).tolist(), reverse=True)
    # bipartite test of blue graph
    col = [-1]*9; bip = True
    for s in range(9):
        if col[s] >= 0: continue
        col[s] = 0; st = [s]
        while st:
            u = st.pop()
            for v in range(9):
                if A[u, v]:
                    if col[v] < 0: col[v] = 1-col[u]; st.append(v)
                    elif col[v] == col[u]: bip = False
    sc = triple_scores(V)
    print("%s: F=%.5f (V_polar best triple=%.4f) blue_e=%d blue_deg=%s bipartite=%s clusters(x>0.9)=%s max|x-1/4|=%.3f" % (
        name, sc.max(), 3*sc.max()-2, A.sum()//2, deg, bip, cl, np.abs(xs-0.25).max()))
    print("   x sorted:", " ".join("%.3f" % v for v in xs))
structure(hesse(), "Hesse")
mf = json.load(open("opt_minF_11.json")); best = min(mf, key=lambda d: d['F']); structure(V_of(best), "min-F optimum")
print("   min-F landscape: values", sorted(round(d['F'], 4) for d in mf)[:10], "... count below Hesse 0.86209:", sum(d['F'] < 0.86208 for d in mf), "of", len(mf))
far = json.load(open("opt_far_12.json"))
for kind in ['xmax', 'xstd', 'blue', 'xmin']:
    L = [d for d in far if d['kind'] == kind and d['F'] < C and d['res'] < 1e-9]
    key = dict(xmax=lambda d: -d['xmax']-d['xstd'], xstd=lambda d: -d['xstd'], blue=lambda d: -d['blue_edges'], xmin=lambda d: d['xmin'])[kind]
    d = min(L, key=key); structure(V_of(d), "T-free, objective "+kind)
print("all 'far' results T-free:", sum(d['F'] < C for d in far), "of", len(far), "; max blue edges among them:", max(d['blue_edges'] for d in far if d['F'] < C))
import glob
base = "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-clock-84-test/search/"
for f in ["partitions-partition-2_2_2_2_1-real.json", "panel-projected-complex.json", "adversarial-icosahedral-subset-complex.json", "main-cyclic-orbits.json"]:
    V, d = load_json(base+f); structure(V, "archived "+f+" clock=%.4f" % d['clock'])
V = np.load(base+"../reducible-limit/record_frame.npy"); structure(V, "record_frame.npy (passes triple test)")

rng = np.random.default_rng(2026); N = 100000; nfree = nT = n = 0; minx_T = []; 
for _ in range(N):
    V = random_tight(rng)
    if residual(V) > 1e-9: continue
    n += 1; G = np.abs(gram(V)); A = G <= T0; np.fill_diagonal(A, False)
    A3 = A.astype(int); tri = np.trace(A3@A3@A3)
    nfree += tri == 0
    if tri == 0 or True:
        if F(V) < C: nT += 1
print("random tight frames (Gaussian start + alternating projection), n=%d: no blue triangle (t0 rule) %.4f ; fail extended polar test %.5f (%d frames; 95%% Wilson approx +-%.5f)" % (
    n, nfree/n, nT/n, nT, 1.96*np.sqrt(max(nT, 1))/n))
