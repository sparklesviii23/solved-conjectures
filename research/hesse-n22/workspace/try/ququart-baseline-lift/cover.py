"""Greedy band cover: FLOAT LP fit (fit4) then EXACT acceptance (verify4 under python3 -IS).
Usage: cover.py v v3 m_start m_end outdir [widths]
Only bands that pass the exact verifier are kept in outdir/bands/.
"""
import sys, os, json, subprocess, io, contextlib, time
from fractions import Fraction as F
import fit4

HERE = os.path.dirname(os.path.abspath(__file__))
v, v3, m, mend, out = sys.argv[1], sys.argv[2], F(sys.argv[3]), F(sys.argv[4]), sys.argv[5]
widths = [F(x) for x in (sys.argv[6].split(',') if len(sys.argv) > 6 else ['1/20', '3/100', '1/50', '1/100', '1/200'])]
os.makedirs(os.path.join(out, 'bands'), exist_ok=True)
log = open(os.path.join(out, 'cover.log'), 'a')


def say(*a):
    s = ' '.join(map(str, a)); print(s, flush=True); log.write(s+'\n'); log.flush()


def exact(path):
    r = subprocess.run(['python3', '-IS', '-c',
                        'import sys,json;sys.path.insert(0,%r);from verify4 import verify;verify(json.load(open(%r)),%r)' % (HERE, path, v3)],
                       capture_output=True, text=True)
    return r.returncode == 0, (r.stdout+r.stderr).strip().splitlines()[-1:]


say('# cover v=%s v3=%s from %s to %s' % (v, v3, m, mend))
while m < mend:
    ok = False
    for wdt in widths:
        mh = min(mend, m+wdt)
        for strat, ns, npg in [('cheap', 6, 8), ('direct', 6, 8), ('cheap', 7, 8)]:
            t0 = time.time()
            b = fit4.Band(v, v3, m, mh, fit4.pgrid(npg), fit4.sgrid(m, mh, v, ns), strategy=strat)
            with contextlib.redirect_stdout(io.StringIO()):
                t = b.solve(verbose=False)
            if t is None or t < 2e-6:
                say('  float [%s,%s] %s ns%d np%d t=%s (%.0fs)' % (m, mh, strat, ns, npg, t, time.time()-t0))
                continue
            name = os.path.join(out, 'bands', '%s_%s_%s.json' % (str(v).replace('/', '-'), str(m).replace('/', '-'), str(mh).replace('/', '-')))
            b.export(path=name)
            good, msg = exact(name)
            say('  float [%s,%s] %s ns%d np%d t=%.2e exact=%s %s (%.0fs)' % (m, mh, strat, ns, npg, t, good, msg, time.time()-t0))
            if good:
                ok = True; break
            os.remove(name)
        if ok:
            break
    if not ok:
        say('STUCK at m=%s' % m); sys.exit(1)
    m = mh
say('COVERED up to %s' % m)
