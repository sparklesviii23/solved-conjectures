"""Float survey: archived frames, explicit K_{4,5} frame, random tight frames."""
import glob, os, sys, json, numpy as np
from framelib import *
rng = np.random.default_rng(7)
base = "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-clock-84-test"
out = {}
print("Hesse:", {k: v for k, v in describe(hesse()).items() if k != 'x_sorted'}, " 8/9 =", 8/9)

print("\n== archived frames (name, clock value, residual, blue edges, blue triangles, F=max triple score, xmin, xmax)")
rows = []
V = np.load(base+"/reducible-limit/record_frame.npy"); 
print("record_frame.npy shape", V.shape)
if V.shape == (3, 9): V = V.T
rows.append(("record_frame.npy", None, V))
for f in sorted(glob.glob(base+"/search/*.json")):
    try:
        V, d = load_json(f)
        if V.shape == (3, 9): V = V.T
        if V.shape != (9, 3): continue
        rows.append((os.path.basename(f), d.get('clock'), V))
    except Exception as e:
        pass
nfree = 0; nT = 0
for name, clock, V in rows:
    V = V/np.linalg.norm(V, axis=1, keepdims=True)
    D = describe(V)
    nfree += D['blue_tri'] == 0; nT += D['F'] < C
    print("%-52s clock=%s res=%.1e blue_e=%2d blue_tri=%2d F=%.4f %s xmin=%.4f xmax=%.4f" % (
        name, ("%.4f" % clock) if isinstance(clock, float) else str(clock)[:8], D['res'], D['blue_edges'], D['blue_tri'], D['F'],
        "FAILS-triple" if D['F'] < C else "passes", D['xmin'], D['xmax']))
print("archived: %d frames, %d blue-triangle-free (t0 rule), %d fail extended polar triple test" % (len(rows), nfree, nT))
D = describe(rows[0][2]/np.linalg.norm(rows[0][2], axis=1, keepdims=True)); print("record frame overlaps x sorted:", D['x_sorted'])

print("\n== explicit K_{4,5} frame")
th = np.array([0, np.pi, np.pi/2, 3*np.pi/2]); et = 2*np.pi*np.arange(5)*2/5
A = np.stack([np.full(4, np.sqrt(3)/2), np.exp(1j*th)/2, np.zeros(4)], 1)
B = np.stack([np.zeros(5), np.sqrt(2/5)*np.exp(1j*et), np.full(5, np.sqrt(3/5))], 1)
K = np.vstack([A, B]); D = describe(K); print(D)
sc = triple_scores(K); print("K45: number of triples passing extended test:", int((sc >= C).sum()), "of 84")

print("\n== random tight frames")
N = 20000; cnt_free = 0; cnt_T = 0; edges = []; Fs = []; keep = []
for n in range(N):
    V = random_tight(rng)
    if residual(V) > 1e-9: continue
    ne, nt = blue_stats(V); f = F(V); Fs.append(f)
    if nt == 0: cnt_free += 1; edges.append(ne)
    if f < C: cnt_T += 1; keep.append(V)
M = len(Fs)
print("N=%d: blue-triangle-free (t0 rule) fraction %.4f ; fail extended polar test fraction %.5f (%d)" % (M, cnt_free/M, cnt_T/M, cnt_T))
print("blue-edge histogram among triangle-free:", np.bincount(edges) if edges else None)
print("F quantiles (min, 1%, 50%, 99%):", np.quantile(Fs, [0, .01, .5, .99]))
for V in keep[:8]:
    D = describe(V); print("  random T-free frame: F=%.4f blue_e=%d xmin=%.3f xmax=%.3f xstd=%.3f" % (D['F'], D['blue_edges'], D['xmin'], D['xmax'], D['xstd']))
