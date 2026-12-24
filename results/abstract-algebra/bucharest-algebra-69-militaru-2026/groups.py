"""Finite groups as multiplication tables; enumeration of all groups of order <= 32.

Every group of order <= 32 is solvable, hence has a normal subgroup N of prime
index p.  Such G is a cyclic extension: G = <g, N>, alpha = (x -> g x g^-1) in
Aut(N), m = g^p in N with alpha(m) = m and alpha^p = conjugation by m.
Conversely every such triple (N, alpha, m) defines a group of order p|N|.
We build all triples from the (recursively built) groups of order n/p and
remove isomorphic copies by an exact isomorphism test.
"""
import itertools, sys
from collections import Counter


class Group:
    def __init__(self, table, name=""):
        self.n = len(table)
        self.T = table
        self.name = name
        n = self.n
        # identity
        self.e = next(i for i in range(n) if all(table[i][j] == j for j in range(n)))
        self.inv = [0] * n
        for i in range(n):
            for j in range(n):
                if table[i][j] == self.e:
                    self.inv[i] = j
                    break
        self._cache = {}

    def mul(self, a, b):
        return self.T[a][b]

    def conj(self, g, x):  # g x g^-1
        return self.T[self.T[g][x]][self.inv[g]]

    def order(self, a):
        k, x = 1, a
        while x != self.e:
            x = self.T[x][a]
            k += 1
        return k

    def orders(self):
        if 'ord' not in self._cache:
            self._cache['ord'] = [self.order(a) for a in range(self.n)]
        return self._cache['ord']

    def closure(self, gens):
        S = {self.e}
        frontier = [self.e]
        gens = list(gens)
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = self.T[x][g]
                    if y not in S:
                        S.add(y)
                        new.append(y)
            frontier = new
        return frozenset(S)

    def center(self):
        if 'Z' not in self._cache:
            T = self.T
            self._cache['Z'] = frozenset(a for a in range(self.n)
                                         if all(T[a][b] == T[b][a] for b in range(self.n)))
        return self._cache['Z']

    def centralizer(self, S):
        T = self.T
        return frozenset(a for a in range(self.n) if all(T[a][s] == T[s][a] for s in S))

    def normalizer(self, H):
        H = frozenset(H)
        return frozenset(g for g in range(self.n)
                         if all(self.conj(g, h) in H for h in H))

    def conj_subgroup(self, g, H):
        return frozenset(self.conj(g, h) for h in H)

    def core(self, H):
        C = set(H)
        for g in range(self.n):
            C &= self.conj_subgroup(g, H)
        return frozenset(C)

    def classes(self):
        if 'cl' not in self._cache:
            seen = set()
            cls = []
            for a in range(self.n):
                if a in seen:
                    continue
                c = frozenset(self.conj(g, a) for g in range(self.n))
                seen |= c
                cls.append(c)
            self._cache['cl'] = cls
        return self._cache['cl']

    def is_abelian(self):
        return len(self.center()) == self.n

    def derived(self):
        T, inv = self.T, self.inv
        comms = {T[T[T[a][b]][inv[a]]][inv[b]] for a in range(self.n) for b in range(self.n)}
        return self.closure(comms)

    def subgroups(self):
        """All subgroups (as frozensets)."""
        if 'sub' in self._cache:
            return self._cache['sub']
        cyc = {self.closure([a]) for a in range(self.n)}
        subs = set(cyc)
        frontier = set(cyc)
        cyc = list(cyc)
        while frontier:
            new = set()
            for H in frontier:
                for C in cyc:
                    if not C <= H:
                        J = self.closure(H | C)
                        if J not in subs:
                            new.add(J)
            subs |= new
            frontier = new
        subs = sorted(subs, key=lambda s: (len(s), sorted(s)))
        self._cache['sub'] = subs
        return subs

    def subgroup_classes(self):
        """Representatives of conjugacy classes of subgroups."""
        if 'subcl' in self._cache:
            return self._cache['subcl']
        seen = set()
        reps = []
        for H in self.subgroups():
            if H in seen:
                continue
            orb = {self.conj_subgroup(g, H) for g in range(self.n)}
            seen |= orb
            reps.append(H)
        self._cache['subcl'] = reps
        return reps

    def gens(self):
        """A small generating set (greedy, preferring large-order elements)."""
        if 'gens' in self._cache:
            return self._cache['gens']
        ords = self.orders()
        cand = sorted(range(self.n), key=lambda a: -ords[a])
        best = None
        # try to find a generating set of minimal size by brute force over small sizes
        for d in range(0, 7):
            for combo in itertools.combinations(cand, d):
                if len(self.closure(combo)) == self.n:
                    best = list(combo)
                    break
            if best is not None:
                break
        self._cache['gens'] = best
        return best

    def fingerprint(self):
        if 'fp' in self._cache:
            return self._cache['fp']
        ords = self.orders()
        T = self.T
        Z = self.center()
        # element profile: (order, centralizer size, order of square, number of square roots)
        sq = [T[a][a] for a in range(self.n)]
        roots = Counter(sq)
        prof = Counter()
        for a in range(self.n):
            cz = sum(1 for b in range(self.n) if T[a][b] == T[b][a])
            prof[(ords[a], cz, ords[sq[a]], roots[a], a in Z)] += 1
        D = self.derived()
        fp = (self.n, len(Z), len(D), tuple(sorted(prof.items())))
        self._cache['fp'] = fp
        return fp


def extend_hom(G, H, gens, imgs):
    """Extend gens->imgs to a map G->H; return list or None if not a hom."""
    phi = [-1] * G.n
    phi[G.e] = H.e
    frontier = [G.e]
    while frontier:
        new = []
        for x in frontier:
            for g, h in zip(gens, imgs):
                y = G.T[x][g]
                v = H.T[phi[x]][h]
                if phi[y] == -1:
                    phi[y] = v
                    new.append(y)
                elif phi[y] != v:
                    return None
        frontier = new
    # consistency on all elements (already visited all; check all edges)
    for x in range(G.n):
        for g, h in zip(gens, imgs):
            if phi[G.T[x][g]] != H.T[phi[x]][h]:
                return None
    return phi


def partial_ok(G, H, gens, imgs):
    """Check that gens->imgs extends to an injective hom on <gens>."""
    phi = {G.e: H.e}
    frontier = [G.e]
    while frontier:
        new = []
        for x in frontier:
            for g, h in zip(gens, imgs):
                y = G.T[x][g]
                v = H.T[phi[x]][h]
                if y not in phi:
                    phi[y] = v
                    new.append(y)
                elif phi[y] != v:
                    return False
        frontier = new
    return len(set(phi.values())) == len(phi)


def element_profile(G):
    T = G.T
    ords = G.orders()
    sq = [T[a][a] for a in range(G.n)]
    roots = Counter(sq)
    res = []
    for a in range(G.n):
        cz = sum(1 for b in range(G.n) if T[a][b] == T[b][a])
        res.append((ords[a], cz, roots[a]))
    return res


def isomorphisms(G, H, first_only=False, bijective=True):
    """Generate isomorphisms G->H (as lists). Uses images of G.gens()."""
    if G.n != H.n:
        return
    gens = G.gens()
    pG, pH = element_profile(G), element_profile(H)
    cands = [[h for h in range(H.n) if pH[h] == pG[g]] for g in gens]

    def rec(i, imgs):
        if i == len(gens):
            phi = extend_hom(G, H, gens, imgs)
            if phi is not None and len(set(phi)) == G.n:
                yield phi
            return
        for h in cands[i]:
            if h in imgs:
                continue
            if i + 1 < len(gens) and not partial_ok(G, H, gens[:i + 1], imgs + [h]):
                continue
            yield from rec(i + 1, imgs + [h])

    for phi in rec(0, []):
        yield phi
        if first_only:
            return


def is_isomorphic(G, H):
    if G.fingerprint() != H.fingerprint():
        return False
    for _ in isomorphisms(G, H, first_only=True):
        return True
    return False


def automorphisms(G):
    """All automorphisms of G as lists."""
    if 'aut' in G._cache:
        return G._cache['aut']
    A = list(isomorphisms(G, G))
    G._cache['aut'] = A
    return A


def cyclic(n):
    return Group([[(i + j) % n for j in range(n)] for i in range(n)], "C%d" % n)


def cyclic_extension(N, alpha, m, p):
    """G = <g,N>, g x g^-1 = alpha(x), g^p = m. Elements (i,x) <-> g^i x, index i*|N|+x."""
    n = N.n
    # powers of alpha^{-1}
    ainv = [0] * n
    for x in range(n):
        ainv[alpha[x]] = x
    pw = [list(range(n))]
    for j in range(1, p):
        pw.append([ainv[y] for y in pw[-1]])  # alpha^{-j}
    T = [[0] * (p * n) for _ in range(p * n)]
    NT = N.T
    for i in range(p):
        for x in range(n):
            a = i * n + x
            for j in range(p):
                axj = pw[j][x]
                for y in range(n):
                    z = NT[axj][y]
                    k = i + j
                    if k >= p:
                        k -= p
                        z = NT[m][z]
                    T[a][j * n + y] = k * n + z
    return Group(T)


def primes(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def compose(a, b):  # a after b
    return [a[x] for x in b]


def power_map(a, k):
    n = len(a)
    r = list(range(n))
    for _ in range(k):
        r = compose(a, r)
    return r


_LIB = {1: [cyclic(1)]}


def groups_of_order(n, verbose=False):
    if n in _LIB:
        return _LIB[n]
    found = []
    for p in primes(n):
        for N in groups_of_order(n // p):
            A = automorphisms(N)
            inner = {}
            for g in range(N.n):
                inner[tuple(N.conj(g, x) for x in range(N.n))] = inner.get(
                    tuple(N.conj(g, x) for x in range(N.n)), []) + [g]
            for alpha in A:
                ap = tuple(power_map(alpha, p))
                if ap not in inner:
                    continue
                for m in inner[ap]:
                    if alpha[m] != m:
                        continue
                    G = cyclic_extension(N, alpha, m, p)
                    fp = G.fingerprint()
                    if any(H.fingerprint() == fp and is_isomorphic(G, H) for H in found):
                        continue
                    found.append(G)
                    if verbose:
                        print("order", n, "new group", len(found), file=sys.stderr)
    _LIB[n] = found
    return found


if __name__ == "__main__" and False:
    tot = 0
    for n in range(1, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 17):
        gs = groups_of_order(n)
        tot += len(gs)
        print(n, len(gs))
    print("total", tot)


def load_library(maxn=32, path=None):
    """Return dict n -> list of Group, using a JSON cache of the tables."""
    import json, os
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "smallgroups_le32.json")
    if os.path.exists(path):
        data = json.load(open(path))
        lib = {int(k): [Group(t) for t in v] for k, v in data.items()}
        if max(lib) >= maxn:
            return {n: lib[n] for n in range(1, maxn + 1)}
    lib = {n: groups_of_order(n) for n in range(1, maxn + 1)}
    json.dump({n: [G.T for G in gs] for n, gs in lib.items()}, open(path, "w"))
    return lib
