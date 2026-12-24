"""Exact re-check (rational coordinates, exact signs, 60-digit angles) of every search optimum."""
import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
from exactcheck import exact_side
fn = sys.argv[1]
out = json.load(open(fn))
neg = 0; best = None
for r in out:
    k = r.get('k'); X = np.array(r['x']).reshape(-1, 3)
    res = []
    for s in (+1, -1):
        try:
            e = exact_side(X, s)
            res.append((float(e['margin']), float(e['margin2']), bool(e['visible']), float(e['tau']), e['ncorners']))
        except Exception as ex:
            res.append(('degenerate: %s' % ex,))
    vals = [x for x in res if len(x) > 1]
    if any(not v[2] for v in vals): neg += 1
    mm = min([v[1] for v in vals], default=None)
    if mm is not None and (best is None or mm < best[0]): best = (mm, r['mode'], k)
    print('k=%-3s %-8s float-search=%.4g  exact: %s' % (k, r['mode'], r['f'], ' ; '.join(
        ('m=%.3e m2=%.3e vis=%s tau=%+.4f nc=%d' % v) if len(v) > 1 else v[0] for v in res)))
print('SUMMARY %s: %d optima, %d with an exactly non-visible side; min exact margin2 %s' % (fn, len(out), neg, best))
