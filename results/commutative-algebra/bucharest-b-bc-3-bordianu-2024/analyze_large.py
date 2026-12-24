# Densities of {n : h(path) = h(cycle)} for ideals and quotients, from exact data (n <= 3019, B-BC-1)
# and hd_large.py output (n >= 3020).  Block frequencies, running frequencies, error bars, Beatty fits.
# Replay: python -I analyze_large.py hdL_main.jsonl [more.jsonl ...]
import sys, os, json
import numpy as np
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'B-BC-1')
D = {}
for fn in ('hd2000.jsonl', 'hd4000.jsonl'):
    for l in open(os.path.join(base, fn)):
        d = json.loads(l); D[d['n']] = d
for fn in sys.argv[1:]:
    for l in open(fn):
        d = json.loads(l); D[d['n']] = d
ns = np.array(sorted(D)); assert np.all(np.diff(ns) == 1), 'gap in n'
H = {X: np.array([D[n]['h' + X] for n in ns]) for X in ('I', 'J', 'SI', 'SJ')}
print('n range', ns[0], ns[-1], 'count', len(ns))
for X in H:
    st = np.diff(H[X]); print('steps', X, sorted(set(st.tolist())))
dI = H['I'] - H['J']; dQ = H['SI'] - H['SJ']
print('h(I)-h(J) values', sorted(set(dI.tolist())), ' h(S/I)-h(S/J) values', sorted(set(dQ.tolist())))
eqI = (dI == 0).astype(float); eqQ = (dQ == 0).astype(float)

def blocks(B, lo=1):
    rows = []
    for a in range(lo, ns[-1] + 1, B):
        m = (ns >= a) & (ns < a + B)
        if a + B - 1 > ns[-1]: break
        rows.append((a, a + B - 1, eqQ[m].mean(), eqI[m].mean()))
    return rows
print('\nblocks of 10^4: range, quotients equal, ideals equal')
R = blocks(10000, 1)
for a, b, q, i in R: print('[%d, %d]  %.4f  %.4f' % (a, b, q, i))
R2 = [r for r in R if r[0] >= 10001]
if len(R2) >= 2:
    q = np.array([r[2] for r in R2]); i = np.array([r[3] for r in R2])
    print('mean of blocks n > 10^4: quotients %.5f +- %.5f (sd %.5f), ideals %.5f +- %.5f (sd %.5f), %d blocks' % (
        q.mean(), q.std(ddof=1) / np.sqrt(len(q)), q.std(ddof=1), i.mean(), i.std(ddof=1) / np.sqrt(len(i)), i.std(ddof=1), len(q)))
for lo in (1000, 10000, 30000):
    m = ns >= lo
    if m.sum(): print('n >= %d: quotients %.5f, ideals %.5f (%d values)' % (lo, eqQ[m].mean(), eqI[m].mean(), m.sum()))
# Beatty-type fits h(n) ~ a n + b on n >= 10^4 (least squares) and residual ranges
m = ns >= 10000
if m.sum() > 100:
    for X in H:
        A = np.vstack([ns[m], np.ones(m.sum())]).T
        a, b = np.linalg.lstsq(A, H[X][m] + 0.5, rcond=None)[0]
        res = H[X][m] + 0.5 - (a * ns[m] + b)
        print('fit %s: h + 1/2 = %.8f n + %.4f, residual range [%.3f, %.3f]' % (X, a, b, res.min(), res.max()))
