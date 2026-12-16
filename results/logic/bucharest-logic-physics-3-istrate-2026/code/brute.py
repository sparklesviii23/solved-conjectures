# Annihilating random walk on hypergraph (Istrate-Bonchis-Marin Def. 18): config w in F_2^V (bitmask);
# move w -> w ^ E[e] allowed iff w & E[e] != 0. Explore reachability vs the linear condition w2 ^ w1 in span{E}.
# Replay: python3 -I brute.py SEED TRIALS
import sys, random, itertools
random.seed(int(sys.argv[1])); TR = int(sys.argv[2])
def reach(n, E, w):
    seen = {w}; st = [w]
    while st:
        x = st.pop()
        for e in E:
            if x & e:
                y = x ^ e
                if y not in seen: seen.add(y); st.append(y)
    return seen
def span(E):
    s = {0}
    for e in E: s |= {x ^ e for x in s}
    return s
def connected(n, E):
    comp = {0}; ch = True
    while ch:
        ch = False
        for e in E:
            vs = {v for v in range(n) if e >> v & 1}
            if vs & comp and not vs <= comp: comp |= vs; ch = True
    return len(comp) == n
stats = {}
for t in range(TR):
    n = random.randint(4, 8); m = random.randint(2, 6)
    E = []
    for _ in range(m):
        k = random.randint(2, min(4, n)); E.append(sum(1 << v for v in random.sample(range(n), k)))
    if not connected(n, E): continue
    Sp = span(E)
    for w1 in range(1, 1 << n):
        R = reach(n, E, w1)
        coset = {w1 ^ s for s in Sp}
        miss = coset - R
        key = 'all' if not miss else ('only0' if miss == {0} else 'more')
        stats[key] = stats.get(key, 0)+1
        if key == 'more' and stats[key] <= 3:
            print('n', n, 'E', [bin(e)[2:].zfill(n)[::-1] for e in E], 'w1', bin(w1)[2:].zfill(n)[::-1], 'missing', [bin(x)[2:].zfill(n)[::-1] for x in sorted(miss)][:6], 'reach', len(R), 'coset', len(coset))
print(stats)
