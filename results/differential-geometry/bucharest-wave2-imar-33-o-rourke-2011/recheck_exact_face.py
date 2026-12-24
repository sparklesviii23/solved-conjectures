"""Exact re-check of face-side optima with exactcheck.exact_face (rational coordinates, exact hull
by brute force, 60-digit angles)."""
import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
from exactcheck import exact_face
from search2 import unpack
fn = sys.argv[1]
out = json.load(open(fn))
bad = 0; best = None
for r in out:
    Q, U = unpack(np.array(r['x']), r['m'], r['k'])
    try:
        e = exact_face(Q, U)
        line = 'm=%.3e m2=%.3e vis=%s tau=%+.4f nc=%d' % (float(e['margin']), float(e['margin2']), e['visible'], float(e['tau']), e['ncorners'])
        if not e['visible']: bad += 1
        if best is None or float(e['margin2']) < best[0]: best = (float(e['margin2']), r['m'], r['k'], r['mode'])
    except Exception as ex:
        line = 'degenerate: %s' % ex
    print('m=%d k=%d %-6s float=%.4g exact: %s' % (r['m'], r['k'], r['mode'], r['f'], line))
print('SUMMARY %s: %d optima, %d exactly non-visible; min exact margin2 %s' % (fn, len(out), bad, best))
