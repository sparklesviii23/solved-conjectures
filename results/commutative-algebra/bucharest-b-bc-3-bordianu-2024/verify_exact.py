# Exact (python integer) verification of the decisive coefficients recorded by hd_large.py at sampled n:
#   witness:  beta^{h+1}_{k_w} < 0  (certifies h(n) <= h exactly),
#   minimum:  beta^{h}_{k_m} >= 0 at the k of smallest quadrature margin in the window.
# Replay: python -I verify_exact.py HDFILE OUT.jsonl STEP [NMIN] [SECONDS]
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exact1 import beta
hd, out, step = sys.argv[1], sys.argv[2], int(sys.argv[3])
nmin = int(sys.argv[4]) if len(sys.argv) > 4 else 0
tl = float(sys.argv[5]) if len(sys.argv) > 5 else 1500
done = set()
if os.path.exists(out):
    for l in open(out): done.add(json.loads(l)['n'])
t0 = time.time(); f = open(out, 'a'); bad = 0
for l in open(hd):
    d = json.loads(l); n = d['n']
    if n < nmin or n % step or n in done: continue
    rec = {'n': n}
    for X in ('I', 'J', 'SI', 'SJ'):
        h = d['h' + X]; kw = d['w' + X][0]; km = d['m' + X][0]
        bw = beta(n, h + 1, kw, X); bm = beta(n, h, km, X)
        rec[X] = [kw, (bw > 0) - (bw < 0), km, (bm > 0) - (bm < 0)]
        if not (bw < 0 and bm >= 0): bad += 1; print('FAIL', n, X, rec[X], flush=True)
    f.write(json.dumps(rec) + '\n'); f.flush()
    if time.time() - t0 > tl: break
print('done; failures', bad, 'time %.0f' % (time.time() - t0))
