# Larger random check of Lemma 5 and of the peeling argument in the Theorem of proof.md.
# Replay: python3 -I decode.py   (seeded, about 1 minute)
# For random trees T (n = 3..6, up to 9 internal nodes) and random spread graphs g in S(T):
#   (a) the n-cliques of g are exactly the bottom clusters of T          (Lemma 5)
#   (b) repeatedly contracting n-cliques recovers T                      (Theorem)
import random, itertools
random.seed(20261224)

def rand_tree(n, k, labels):
    """random tree with k internal nodes, children ordered arbitrarily; leaves from labels"""
    t = [labels.pop()]           # start from a single leaf; nested lists = internal nodes
    root = t[0]
    leaves_list = [root]
    # grow: replace a random leaf by a corolla of n leaves (one keeps the label)
    tree = root
    def replace(tr, old, new):
        if tr == old: return new
        if isinstance(tr, tuple): return tuple(replace(c, old, new) for c in tr)
        return tr
    for _ in range(k):
        old = random.choice(leaves_list)
        newl = [old] + [labels.pop() for _ in range(n - 1)]
        tree = replace(tree, old, tuple(newl))
        leaves_list += newl[1:]
    return tree

def L(t):
    return frozenset([t]) if not isinstance(t, tuple) else frozenset().union(*map(L, t))

def internal_nodes(t):
    if not isinstance(t, tuple): return []
    return [t] + [x for c in t for x in internal_nodes(c)]

def rand_spread(t):
    E = set()
    for u in internal_nodes(t):
        ends = {}
        for i, x in enumerate(u):
            others = [j for j in range(len(u)) if j != i]
            if isinstance(x, tuple):
                while True:
                    pts = {j: random.choice(sorted(L(x))) for j in others}
                    kids = {next(d for d, c in enumerate(x) if pts[j] in L(c)) for j in others}
                    if len(kids) >= 2: break
            else:
                pts = {j: x for j in others}
            ends[i] = pts
        for i, j in itertools.combinations(range(len(u)), 2):
            E.add(frozenset((ends[i][j], ends[j][i])))
    return E

def n_cliques(E, V, n):
    adj = {v: set() for v in V}
    for e in E:
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    out = set()
    def grow(Q, cand):
        if len(Q) == n: out.add(frozenset(Q)); return
        for v in sorted(cand):
            if v > Q[-1]: grow(Q + [v], cand & adj[v])
    for v in V: grow([v], adj[v])
    return out

def canon(t):
    return frozenset([t]) if not isinstance(t, tuple) else frozenset(canon(c) for c in t)

def decode(E, V, n):
    """peel n-cliques; returns a canonical tree"""
    V = set(V); E = set(E); sub = {}
    fresh = max(V)
    while len(V) > 1:
        Qs = n_cliques(E, V, n)
        if not Qs: return None
        Q = min(Qs, key=sorted)
        fresh += 1; ell = fresh
        sub[ell] = frozenset(Q)
        newE = set()
        for e in E:
            if e <= Q: continue
            newE.add(frozenset(ell if x in Q else x for x in e))
        if len(newE) != len([e for e in E if not e <= Q]): return None   # double neighbour
        E = newE; V = (V - Q) | {ell}
    (r,) = V
    def fix(x): return frozenset([x]) if x not in sub else frozenset(fix(y) for y in sub[x])
    return fix(r)

ok = True; cnt = 0
for trial in range(600):
    n = random.choice([3, 3, 4, 5, 6]); k = random.randint(2, 9 if n <= 4 else 6)
    m = 1 + k * (n - 1); labels = list(range(m)); random.shuffle(labels)
    t = rand_tree(n, k, labels)
    g = rand_spread(t)
    bottoms = {L(u) for u in internal_nodes(t) if all(not isinstance(c, tuple) for c in u)}
    ok &= (n_cliques(g, range(m), n) == bottoms)
    ok &= (decode(g, range(m), n) == canon(t))
    cnt += 1
print(f'{cnt} random (tree, spread graph) pairs, n in 3..6, up to {1+9*3} leaves:', 'PASS' if ok else 'FAIL')

# negative control: the 'representative vertex' graph (all edges at u from a child C leave
# from one fixed vertex of C) is not spread; it should show n-cliques that are not bottom clusters
bad = 0
for trial in range(200):
    n = 3; k = random.randint(2, 6); m = 1 + k * (n - 1); labels = list(range(m)); random.shuffle(labels)
    t = rand_tree(n, k, labels); E = set()
    for u in internal_nodes(t):
        reps = [min(L(x)) for x in u]
        for a, b in itertools.combinations(reps, 2): E.add(frozenset((a, b)))
    bottoms = {L(u) for u in internal_nodes(t) if all(not isinstance(c, tuple) for c in u)}
    bad += (n_cliques(E, range(m), n) != bottoms)
print(f'negative control: {bad} of 200 non-spread graphs have extra n-cliques (expected > 0)')
