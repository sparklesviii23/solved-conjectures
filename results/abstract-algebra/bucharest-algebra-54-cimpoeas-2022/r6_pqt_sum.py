# r6_pqt_sum.py FILE : compact summary of a PQT output file (r6_pqt_tops.g / r6_pqt_small.g format).
# For each (top, class): PASS (with s) or FAIL; for FAIL the best chi0 (fewest hits), its N-hits and
# A-hits as (index, t) pairs; a hit with t = 1 needs the named subgroup to fix a Lagrangian.
import sys, re
for line in open(sys.argv[1]):
    if line.startswith('#'): continue
    m = re.match(r'(.*?) (triv|\|A/K\|=\d+) : (PASS.*|FAIL.*)$', line.strip())
    if not m: print('?', line[:80]); continue
    head, cl, res = m.groups()
    if res.startswith('PASS'):
        print('%s | %s | %s' % (head, cl, res)); continue
    body = res[5:]
    if not body.startswith('['):
        print('%s | %s | FAIL %s' % (head, cl, body)); continue
    data = eval(body.replace('"', "'"))
    best = min(data, key=lambda h: (len(h[1]) + len(h[2])))
    nh = sorted(set((a, t) for a, t, _ in best[1])); ah = sorted(set((a, t) for a, t, _ in best[2]))
    lag = all(t == 1 for _, t in nh)
    print('%s | %s | FAIL chi0=%d N=%s A=%s' % (head, cl, best[0], nh, ah))
