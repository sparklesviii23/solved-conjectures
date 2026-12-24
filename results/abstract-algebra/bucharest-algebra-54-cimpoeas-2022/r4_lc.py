# r4_lc.py FILE [FILE ...] : length criterion LC of proof_r4.md (Theorem 1.4) on block data in the r2r_core2.g
# format. For each block B (degrees d, non-monomial flags from GAP), with g = gcd(d):
#   LC holds  <=>  |B| + #nonmonomial(B) > sum(d)/g      (then the block is not free).
# Prints one line per group: id, number of blocks, number passing LC; and a TOTAL line.
import sys
from math import gcd
from functools import reduce
sol = {}
try:
    for line in open('r3_solvable_le600.txt'):
        a, b = line.split(); sol[a] = (b == 'true')
except OSError:
    pass
tot = {'blocks': 0, 'LC': 0, 'solv_blocks': 0, 'solv_LC': 0}
for fn in sys.argv[1:]:
    gid = None
    for line in open(fn):
        t = line.split()
        if not t: continue
        if t[0] == 'G':
            gid = t[1] + '_' + t[2]; seen = set()
        elif t[0] == 'B':
            s = line[2:].strip(); i = s.index(']')
            d = eval(s[:i+1]); nm = eval(s[i+1:].strip().replace('true', 'True').replace('false', 'False'))
            key = (tuple(d), tuple(nm))
            if key in seen: continue
            seen.add(key)
            g = reduce(gcd, d); ok = len(d) + sum(nm) > sum(x // g for x in d)
            s_ = sol.get(gid, True)
            tot['blocks'] += 1; tot['LC'] += ok
            if s_: tot['solv_blocks'] += 1; tot['solv_LC'] += ok
            print(gid, 'solvable' if s_ else 'nonsolvable', d, 'NM=%d' % sum(nm), 'LC' if ok else '-')
print('TOTAL', tot)
