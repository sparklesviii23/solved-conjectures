# Exhaustive check of the graph criterion (all connected graphs on n <= 6 vertices, all pairs w1, w2):
#   w2 reachable from w1  iff  w2 == w1  or  (w1 != 0, |w2| <= |w1|, |w2| = |w1| mod 2)
# and of the complement duality on random hypergraphs:  w1 ->* w2  iff  ~w2 ->* ~w1.
# Replay: python3 -I graph_check.py
import itertools, random
def reach(E, w):
    seen = {w}; st = [w]
    while st:
        x = st.pop()
        for e in E:
            if x & e:
                y = x ^ e
                if y not in seen: seen.add(y); st.append(y)
    return seen
def connected(n, E):
    comp = {0}; ch = True
    while ch:
        ch = False
        for e in E:
            vs = {v for v in range(n) if e >> v & 1}
            if vs & comp and not vs <= comp: comp |= vs; ch = True
    return len(comp) == n
graphs = pairs = 0
for n in range(2, 7):
    allE = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(n), 2)]
    for mask in range(1, 1 << len(allE)):
        E = [allE[i] for i in range(len(allE)) if mask >> i & 1]
        if not connected(n, E): continue
        graphs += 1
        for w1 in range(1 << n):
            R = reach(E, w1)
            for w2 in range(1 << n):
                c1, c2 = bin(w1).count('1'), bin(w2).count('1')
                pred = w2 == w1 or (w1 != 0 and c2 <= c1 and (c1-c2) % 2 == 0)
                assert pred == (w2 in R), (n, E, w1, w2)
                pairs += 1
print('graph criterion verified on', graphs, 'connected labelled graphs with n <= 6,', pairs, 'pairs')
random.seed(5); hyp = 0
for t in range(300):
    n = random.randint(3, 7); E = [sum(1 << v for v in random.sample(range(n), random.randint(2, n))) for _ in range(random.randint(1, 6))]
    if not connected(n, E): continue
    A = (1 << n)-1; Rs = {w: reach(E, w) for w in range(1 << n)}
    for w1 in range(1 << n):
        for w2 in range(1 << n):
            assert (w2 in Rs[w1]) == ((A ^ w1) in Rs[A ^ w2])
    hyp += 1
print('complement duality verified on', hyp, 'random connected hypergraphs (n <= 7)')
