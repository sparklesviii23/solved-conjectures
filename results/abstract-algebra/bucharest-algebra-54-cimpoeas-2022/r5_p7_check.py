# r5_p7_check.py : compare the monomial characters of the faithful block of 7^{1+2}:2.S4^- (r5_p7.txt) with the
# Q-level model of Proposition 2.3 (r5_2O_qdata.txt): T_L for |C| in {1,2,3,6} and gamma*Mon(Q).
# Comparison up to relabelling inside each degree: the multiset of degree profiles must agree for some gamma.
import sys
from itertools import product
sys.path.insert(0, '.')
exec(open('r5_free.py').read().split('tot = {}')[0])
D = None; S = {}; C = []; H = []
for line in open('r5_2O_qdata.txt'):
    t = line.split()
    if t[0] == 'D': D = eval(line[2:])
    elif t[0] == 'S': S[(int(t[1]) - 1, int(t[2]) - 1)] = eval(line.split(None, 3)[3])
    elif t[0] == 'C': C.append((int(t[1]), tuple(eval(line.split(None, 3)[3]))))
    elif t[0] == 'H': H.append(tuple(eval(line.split(None, 2)[2])))
k = len(D)
def mul(u, v):
    w = [0] * k
    for i in range(k):
        for j in range(k):
            if u[i] and v[j]:
                s = S[(min(i, j), max(i, j))]
                for l in range(k): w[l] += u[i] * v[j] * s[l]
    return tuple(w)
def prof(v, degs):
    return tuple(sum(x for x, d in zip(v, degs) if d == e) for e in sorted(set(degs)))
blk = parse('r5_p7.txt')[0]['blocks'][0]
gdeg = [d // 7 for d in blk['degs']]
actual = sorted(prof(m, gdeg) for m in set(blk['mons']))
TL = [v for n, v in C if n in {1, 2, 3, 6}]
cands = [c for c in product(*[range(7 // d + 1) for d in D]) if sum(a * d for a, d in zip(c, D)) == 7]
hits = []
for g in cands:
    model = sorted(prof(m, D) for m in set(TL + [mul(g, h) for h in H]))
    if model == actual: hits.append(g)
print('actual block: %d monomial vectors' % len(actual))
print('gamma reproducing the degree profiles:', hits)
