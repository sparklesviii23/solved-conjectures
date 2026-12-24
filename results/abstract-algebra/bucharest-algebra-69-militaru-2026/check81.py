"""Independent check that group 81#14 (local numbering) satisfies the hypothesis of
Theorem 2.2 of the source: some z in Z(G)\\1 such that for EVERY subgroup K with z not in K
and every c in C_G(K), N_G(K) cap C_G(c) is not contained in K Z(G).
Also prints invariants of the group.  Usage: python -I check81.py"""
import sys, os, json
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import Group
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, 'smallgroups_extra.json')))
G = Group(d['81'][13])
Z = G.center()
print('order', G.n, '|Z|', len(Z), "|G'|", len(G.derived()), 'element orders', dict(sorted(Counter(G.orders()).items())))
subs = G.subgroups()
print('subgroups', len(subs))
for z in sorted(Z):
    if z == G.e:
        continue
    bad = []
    for K in subs:
        if z in K:
            continue
        NK = G.normalizer(K)
        KZ = G.closure(K | Z)
        for c in G.centralizer(K):
            if (NK & G.centralizer([c])) <= KZ:
                bad.append((len(K), c))
    print('z =', z, 'order', G.order(z), ': admissible (K,c) with z not in K:', len(bad))
# lower central series and a description
T, inv = G.T, G.inv
cur = set(range(G.n)); ser = [G.n]
while len(cur) > 1:
    cur = set(G.closure({T[T[T[a][b]][inv[a]]][inv[b]] for a in range(G.n) for b in cur})); ser.append(len(cur))
print('lower central series orders', ser)
mx = Counter(len(G.closure(H)) for H in subs if len(H) == 27)
from names import describe, subgroup_group
print('maximal subgroups', Counter(describe(subgroup_group(G, H)) for H in subs if len(H) == 27))
print('Omega_1 size', len(G.closure([a for a in range(G.n) if G.orders()[a] <= 3])))
