# Consistency of the explicit statements (QP), (QN1), (QN2) with the exact data (data/low_1e5.jsonl), and the
# exact input used for 10^5 < n <= 10^5 + 3 in proof_part1_all_n.md:  A(m) >= a(m) for 99997 <= m <= 10^5.
#   a(m) = floor(c0 m + c1^{S/I} - 0.3),  A = hdepth(S/I),  A' = hdepth(S/J).
# The floors are evaluated with the certified enclosures of c0 and c1^{S/I} (qconst.py) and asserted unambiguous.
# Replay: python edge_check.py
import json
import mpmath as mp
from mpmath import iv
from qconst import tangency
iv.dps = 40
TG = tangency(); C0, C1 = TG['c0'], TG['c1I']
def a(m):
    v = C0*m + C1 - iv.mpf('0.3'); f = mp.floor(v.a); assert f == mp.floor(v.b); return int(f)
D = {}
for line in open('../data/low_1e5.jsonl'):
    r = json.loads(line); D[r['n']] = (r['hSI'], r['hSJ'])
for m in range(99997, 100001):
    assert D[m][0] >= a(m), m
print('A(m) >= a(m) for 99997 <= m <= 100000: OK')
bad = {'QP': [], 'QN1': [], 'QN2': []}
for n in range(1000, 100001):
    A, Ap = D[n]
    if A < a(n): bad['QP'].append(n)
    if A > a(n-3) + 2: bad['QN1'].append(n)
    if Ap > a(n-4) + 2: bad['QN2'].append(n)
for k, v in bad.items():
    print('%s fails for %d values of 1000 <= n <= 10^5%s' % (k, len(v), (', largest %d' % max(v)) if v else ''))
