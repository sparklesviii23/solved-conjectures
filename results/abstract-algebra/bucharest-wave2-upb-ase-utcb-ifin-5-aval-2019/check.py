# Checks for proof.md (Conjecture 2.10 of arXiv 1912.06563).
# Replay: python3 -I check.py
# 1. image of each free-operad tree under eq. (12) == sum of S(T) with coefficient 1   (Lemma 1)
# 2. every clique of size >=3 in a graph of S(T) is a transversal at its lca          (Lemma 3)
# 3. the canonical spread graph G_T lies in S(T') only for T' = T                       (Theorem)
# 4. exhaustive: every spread graph of S(T) lies in no other S(T')                       (Theorem)
# 5. n = 2 needs characteristic != 2: rank over F_2 drops already at 3 leaves            (Remark)
import itertools, sys

def trees(labels, k, n):
    labels = tuple(sorted(labels))
    if k == 0:
        if len(labels) == 1: yield labels[0]
        return
    def parts(rem, nb, kl):
        if nb == 0:
            if not rem and kl == 0: yield []
            return
        m = rem[0]; rest = rem[1:]
        for ki in range(kl + 1):
            size = 1 + ki * (n - 1)
            for others in itertools.combinations(rest, size - 1):
                blk = (m,) + others
                rem2 = tuple(x for x in rest if x not in others)
                for tail in parts(rem2, nb - 1, kl - ki):
                    yield [(blk, ki)] + tail
    for P in parts(labels, n, k - 1):
        for subs in itertools.product(*[list(trees(b, ki, n)) for b, ki in P]):
            yield frozenset(subs)

def leaves(t):
    if not isinstance(t, frozenset): return frozenset([t])
    return frozenset().union(*[leaves(c) for c in t])

def nodes(t):
    """list of internal nodes as lists of child leaf-sets"""
    if not isinstance(t, frozenset): return []
    out = [[leaves(c) for c in t]]
    for c in t: out += nodes(c)
    return out

def kids_sorted(t):
    return sorted(t, key=lambda c: min(leaves(c)))

# ---- operad composition, eq. (12) of the source ----
def compose(vec1, p, vec2, V2):
    out = {}
    for g1, c1 in vec1.items():
        nb = [next(iter(e - {p})) for e in g1 if p in e]
        base = frozenset(e for e in g1 if p not in e)
        for g2, c2 in vec2.items():
            for f in itertools.product(V2, repeat=len(nb)):
                g = set(base) | set(g2)
                for v, w in zip(nb, f): g.add(frozenset((v, w)))
                g = frozenset(g)
                out[g] = out.get(g, 0) + c1 * c2
    return {g: c for g, c in out.items() if c}

def image(t):
    if not isinstance(t, frozenset): return ({}, (t,))
    kids = list(t)
    ph = [('p', i) for i in range(len(kids))]
    vec = {frozenset(frozenset(e) for e in itertools.combinations(ph, 2)): 1}
    L = []
    for c, p in zip(kids, ph):
        if isinstance(c, frozenset):
            v2, L2 = image(c)
            # rename placeholders of the subtree to avoid clashes
            vec = compose(vec, p, v2, L2); L += L2
        else:
            vec = {frozenset(frozenset(c if x == p else x for x in e) for e in g): co for g, co in vec.items()}
            L.append(c)
    return vec, tuple(L)

def S_of(t):
    """S(T): one edge between every pair of sibling blocks"""
    choices = []
    for ch in nodes(t):
        for A, B in itertools.combinations(ch, 2):
            choices.append([frozenset((a, b)) for a in A for b in B])
    return [frozenset(c) for c in itertools.product(*choices)]

def member(G, t):
    for ch in nodes(t):
        for A, B in itertools.combinations(ch, 2):
            if sum(1 for e in G if (e & A) and (e & B)) != 1: return False
    return True   # edge count is then automatic once |G| matches

def spread_canonical(t):
    """for each node u, child C_i internal with children D_1<D_2<...: the first
    sibling pair uses min(D_1), the others use min(D_2)"""
    E = set()
    def endpoint(c, k):
        if not isinstance(c, frozenset): return c
        ds = kids_sorted(c)
        return min(leaves(ds[0] if k == 0 else ds[1]))
    def rec(t):
        if not isinstance(t, frozenset): return
        ks = kids_sorted(t)
        for i, c in enumerate(ks):
            rec(c)
        for i, j in itertools.combinations(range(len(ks)), 2):
            ki = [x for x in range(len(ks)) if x != i].index(j)
            kj = [x for x in range(len(ks)) if x != j].index(i)
            E.add(frozenset((endpoint(ks[i], ki), endpoint(ks[j], kj))))
    rec(t)
    return frozenset(E)

def is_spread(G, t):
    """every internal child C of every node u: endpoints in C of the n-1 edges at u
    lie in at least two different children of C"""
    if not isinstance(t, frozenset): return True
    ks = list(t)
    for i, c in enumerate(ks):
        if isinstance(c, frozenset):
            Lc = leaves(c); dsets = [leaves(d) for d in c]
            ends = set()
            for j, c2 in enumerate(ks):
                if j == i: continue
                L2 = leaves(c2)
                for e in G:
                    if (e & Lc) and (e & L2):
                        (x,) = tuple(e & Lc)
                        ends.add(next(k for k, D in enumerate(dsets) if x in D))
            if len(ends) < 2: return False
        if not is_spread(G, c): return False
    return True

def cliques_ok(G, t, V, n):
    """Lemma 3: every clique Q, |Q|>=3, meets each child of lca(Q) in <=1 vertex"""
    adj = {v: set() for v in V}
    for e in G:
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    def lca_children(Q, t):
        while True:
            ch = [c for c in t if Q <= leaves(c)]
            if not ch: return [leaves(c) for c in t]
            t = ch[0]
    for r in range(3, n + 1):
        for Q in itertools.combinations(V, r):
            if all(b in adj[a] for a, b in itertools.combinations(Q, 2)):
                for C in lca_children(frozenset(Q), t):
                    if len(C & set(Q)) > 1: return False
    return True

def rank_mod(vecs, p):
    piv = {}; r = 0
    key_of = lambda g: tuple(sorted(tuple(sorted(e)) for e in g))
    for v in vecs:
        v = {key_of(k): c % p for k, c in v.items() if c % p}
        while v:
            key = min(v)
            if key in piv:
                b = piv[key]; f = v[key] * pow(b[key], -1, p) % p
                for kk, cc in b.items():
                    v[kk] = (v.get(kk, 0) - f * cc) % p
                    if v[kk] == 0: del v[kk]
            else:
                piv[key] = v; r += 1; break
    return r

ok = True
def report(name, good):
    global ok
    ok &= good
    print(('PASS ' if good else 'FAIL ') + name, flush=True)

# 1 + 2: image == S(T), coefficient 1; clique lemma
for n, kmax in [(2, 3), (3, 2), (4, 2), (3, 3)]:
    for k in range(1, kmax + 1):
        m = 1 + k * (n - 1); V = list(range(m))
        T = list(trees(V, k, n)); good1 = good2 = True
        for t in T:
            img, _ = image(t); S = S_of(t)
            good1 &= (set(img) == set(S) and all(c == 1 for c in img.values()) and len(S) == len(set(S)))
            if n >= 3:
                good2 &= all(cliques_ok(G, t, V, n) for G in S)
        report(f'Lemma1 image=S(T), coeff 1: n={n} arity {m} ({len(T)} trees)', good1)
        if n >= 3: report(f'Lemma3 cliques transversal: n={n} arity {m}', good2)

# 3: canonical spread witness is unique
for n, kmax in [(3, 3), (4, 3), (5, 2), (6, 2)]:
    for k in range(2, kmax + 1):
        m = 1 + k * (n - 1); V = list(range(m))
        T = list(trees(V, k, n)); good = True
        for t in T:
            G = spread_canonical(t)
            good &= member(G, t) and is_spread(G, t)
            good &= sum(1 for t2 in T if member(G, t2)) == 1
        report(f'Theorem canonical witness unique: n={n} arity {m} ({len(T)} trees)', good)

# 4: exhaustive over all spread graphs
for n, k in [(3, 2), (3, 3), (4, 2)]:
    m = 1 + k * (n - 1); V = list(range(m))
    T = list(trees(V, k, n)); good = True; nsp = 0; nuniq = 0; tot = 0
    for t in T:
        for G in S_of(t):
            tot += 1
            cnt = sum(1 for t2 in T if member(G, t2))
            nuniq += (cnt == 1)
            if is_spread(G, t):
                nsp += 1; good &= (cnt == 1)
    report(f'Theorem all spread graphs unique: n={n} arity {m}: {nsp} spread / {nuniq} unique / {tot} graphs', good)

# 5: characteristic remark for n = 2 and full rank mod 2 for n = 3
for n, k in [(2, 2), (2, 3), (3, 2), (3, 3)]:
    m = 1 + k * (n - 1); V = list(range(m))
    imgs = [dict.fromkeys(S_of(t), 1) for t in trees(V, k, n)]
    print(f'info n={n} arity {m}: {len(imgs)} trees, rank mod 2 = {rank_mod(imgs, 2)}, rank mod 10007 = {rank_mod(imgs, 10007)}', flush=True)

print('ALL PASS' if ok else 'SOME FAIL')
