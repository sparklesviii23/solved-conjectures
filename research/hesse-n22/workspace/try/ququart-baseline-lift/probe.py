"""FLOAT probe: best LP margin for listed bands. Usage: probe.py v3 'v,ml,mh,strat;...' [ns] [np]"""
import sys, io, contextlib
from fractions import Fraction as F
import fit4
v3 = sys.argv[1]; ns = int(sys.argv[3]) if len(sys.argv) > 3 else 6; npg = int(sys.argv[4]) if len(sys.argv) > 4 else 8
for job in sys.argv[2].split(';'):
    v, ml, mh, st = job.split(',')
    b = fit4.Band(v, v3, ml, mh, fit4.pgrid(npg), fit4.sgrid(ml, mh, v, ns), strategy=st)
    with contextlib.redirect_stdout(io.StringIO()):
        t = b.solve(verbose=False)
    ex = '' if t is None else 'eta=%.3f beta=%.3f glob=%.3f' % (b.z[b.iE], b.z[b.iB], b.z[b.iG])
    print('PROBE v=%s v3=%s [%s,%s] %s ns=%d np=%d t=%s %s' % (v, v3, ml, mh, st, ns, npg, 'None' if t is None else '%.3e' % t, ex), flush=True)
