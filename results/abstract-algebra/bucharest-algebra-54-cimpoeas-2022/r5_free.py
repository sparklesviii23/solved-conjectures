# r5_free.py FILE ... : for every block in r2r_core2.g format, print degrees, the length criterion LC
# (proof_r4.md Thm 1.4) and the exact freeness of the block monoid M_lambda: atoms = minimal generators
# among the monomial characters of the block; M_lambda is free iff the atoms are linearly independent
# (relations_r2.md Fact 0.1, Lemma 0.4). A non-free block gives P(G, chi) directly.
import sys
from math import gcd
from functools import reduce
sys.path.insert(0, '.')
from r5_monoid import Monoid, rank

def parse(fn):
    out = []; cur = None; blk = None
    for line in open(fn):
        t = line.split()
        if not t: continue
        if t[0] == 'G':
            cur = {'name': ' '.join(t[1:]), 'blocks': []}; out.append(cur)
        elif t[0] == 'B':
            s = line[2:].strip(); i = s.index(']')
            blk = {'degs': eval(s[:i+1]),
                   'nonmon': eval(s[i+1:].strip().replace('true', 'True').replace('false', 'False')),
                   'mons': []}
            cur['blocks'].append(blk)
        elif t[0] == 'M' and line[1] == ' ':
            blk['mons'].append(tuple(eval(line[2:])))
    return out

tot = {}
for fn in sys.argv[1:]:
    for G in parse(fn):
        seen = set()
        for b in G['blocks']:
            key = (tuple(b['degs']), tuple(b['nonmon']), tuple(sorted(b['mons'])))
            if key in seen: continue
            seen.add(key)
            degs = b['degs']; g = reduce(gcd, degs); k = len(degs); nm = sum(b['nonmon'])
            D = sum(d // g for d in degs)
            lc = k + nm > D
            M = Monoid(b['mons']); A = M.atoms(); r = rank(A)
            free = (len(A) == r)
            print('%s | degs %s | |B|=%d |NM|=%d sum d/g=%d LC=%s | atoms=%d rank=%d free=%s maxlen=%d'
                  % (G['name'], degs, k, nm, D, lc, len(A), r, free, max(sum(a) for a in A)))
            tot[(lc, free)] = tot.get((lc, free), 0) + 1
print('TOTAL (LC, free) ->', tot)
