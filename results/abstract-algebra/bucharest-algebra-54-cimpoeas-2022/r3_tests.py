# r3_tests.py FILE [FILE ...] : apply the round-3 block certificates (proof_r3.md, Section 5) to core blocks
# written in the r2r_core2.g format (lines "G n i name", "B [degs] [nonmon flags]", "M [vector]").
# For each distinct block it prints one line: id, degrees, and the first test that certifies the block:
#   R1  : all degrees in the block are equal (Theorem 3.1)
#   UK  : unsplit-companion test (Lemma 4.1 / Proposition 4.2): with U = characters of degree g_B, there is no
#         consistent choice of atoms a_chi (chi in U) such that every monomial m satisfies m - sum m_chi a_chi in M_B
#   none: neither test certifies (the block is then certified only by the round-2 atom relation)
import sys
from math import gcd
from functools import reduce
from itertools import product

def parse(fn):
    out = []; cur = None; blk = None
    for line in open(fn):
        t = line.split()
        if not t: continue
        if t[0] == 'G':
            cur = {'id': (int(t[1]), int(t[2])), 'name': ' '.join(t[3:-1]), 'blocks': []}; out.append(cur)
        elif t[0] == 'B':
            s = line[2:].strip(); i = s.index(']')
            blk = {'degs': eval(s[:i+1]),
                   'nonmon': eval(s[i+1:].strip().replace('true', 'True').replace('false', 'False')),
                   'mons': []}
            cur['blocks'].append(blk)
        elif t[0] == 'M':
            blk['mons'].append(tuple(eval(line[2:])))
    return out

class Monoid:
    def __init__(self, gens):
        self.gens = sorted(set(gens), key=lambda v: (sum(v), v))
        self.memo = {}
    def member(self, v):
        # is v (a nonnegative integer vector) a sum of generators? (0 counts as member)
        if any(x < 0 for x in v): return False
        if sum(v) == 0: return True
        if v in self.memo: return self.memo[v]
        # the generator used must cover the first nonzero coordinate: branch only on those
        i0 = next(i for i, x in enumerate(v) if x)
        res = False
        for g in self.gens:
            if g[i0] and all(g[i] <= v[i] for i in range(len(v))):
                w = tuple(v[i] - g[i] for i in range(len(v)))
                if self.member(w): res = True; break
        self.memo[v] = res
        return res

def test_block(b):
    degs, nonmon, mons = b['degs'], b['nonmon'], b['mons']
    k = len(degs)
    if any(nonmon) and len(set(degs)) == 1:
        return 'R1'
    g = reduce(gcd, degs)
    U = [j for j in range(k) if degs[j] == g]
    Unm = [j for j in U if nonmon[j]]
    if not Unm:
        return 'none'
    M = Monoid(mons)
    e = lambda j: tuple(1 if i == j else 0 for i in range(k))
    # candidates for a_chi: monomial vectors with chi-coefficient 1 and no other U-constituent
    cand = {}
    for j in U:
        if not nonmon[j]:
            cand[j] = [e(j)]; continue
        cs = [a for a in mons if a[j] == 1 and a != e(j) and all(a[u] == 0 for u in U if u != j)]
        # single-chi filter: m - m_j a must lie in M after removing the other U-parts later; use the
        # necessary condition a <= m componentwise on non-U coordinates for every m with m_j >= 1
        cs = [a for a in cs if all(all(m[j]*a[i] <= m[i] for i in range(k) if i not in U)
                                   for m in mons if m[j] >= 1)]
        cand[j] = cs
        if not cs:
            return 'UK'
    keys = U
    nonu = [i for i in range(k) if i not in U]
    for choice in product(*[cand[j] for j in keys]):
        ok = True
        for m in mons:
            w = list(m)
            for j, a in zip(keys, choice):
                if m[j]:
                    for i in range(k): w[i] -= m[j]*a[i]
            if not M.member(tuple(w)): ok = False; break
        if ok:
            return 'none'
    return 'UK'

if __name__ == '__main__':
    tot = {}
    for fn in sys.argv[1:]:
        for gr in parse(fn):
            seen = set()
            for b in gr['blocks']:
                key = (tuple(b['degs']), tuple(sorted(b['mons'])))
                if key in seen: continue
                seen.add(key)
                r = test_block(b)
                tot[r] = tot.get(r, 0) + 1
                print('%d_%d' % gr['id'], r, b['degs'], gr['name'])
    print('TOTAL', tot)
