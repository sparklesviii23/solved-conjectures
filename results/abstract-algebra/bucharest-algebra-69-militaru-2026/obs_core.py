"""Core routines for the orbit-type criterion (obstruction.md, Theorem 1).

A finite group is given by its Cayley table T (T[a][b] = a*b, elements 0..n-1).
For a group G we compute
  * all subgroups and their conjugacy classes,
  * the orbit types (H, c): H <= G, c in C_G(H), up to simultaneous conjugation,
  * admissibility  N_G(H) cap C_G(c) = H Z(G),
  * Aut(G) (full list) and its action on types,
and decide the criterion of Theorem 1:
  G = Aut(rack)  iff  there is a set U of admissible types with Z(G) not in H
  such that Z(G) -> prod_U Z(G)/(Z(G) cap H) is bijective, and the stabiliser
  of U in Out(G) has a regular orbit on the subsets of
  Omega = {admissible types with Z(G) <= H}.
Pure Python, no external packages.
"""
import itertools, random


class Grp:
    def __init__(self, T, name=""):
        self.T = T
        self.n = n = len(T)
        self.name = name
        self.e = next(i for i in range(n) if all(T[i][j] == j for j in range(n)))
        self.inv = [None] * n
        for a in range(n):
            row = T[a]
            for b in range(n):
                if row[b] == self.e:
                    self.inv[a] = b
                    break
        self._sub = None

    # basic operations
    def m(self, a, b):
        return self.T[a][b]

    def conj(self, g, x):  # g x g^-1
        return self.T[self.T[g][x]][self.inv[g]]

    def order(self, a):
        k, x = 1, a
        while x != self.e:
            x = self.T[x][a]
            k += 1
        return k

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
        return frozenset(a for a in range(self.n) if all(self.T[a][b] == self.T[b][a] for b in range(self.n)))

    def centralizer(self, S):
        S = list(S)
        return frozenset(a for a in range(self.n) if all(self.T[a][b] == self.T[b][a] for b in S))

    def normalizer(self, H):
        return frozenset(g for g in range(self.n) if all(self.conj(g, h) in H for h in H))

    def conj_sub(self, g, H):
        return frozenset(self.conj(g, h) for h in H)

    def core(self, H):
        C = set(H)
        for g in range(self.n):
            C &= self.conj_sub(g, H)
        return frozenset(C)

    def classes(self):
        seen = set()
        cl = []
        for a in range(self.n):
            if a in seen:
                continue
            K = frozenset(self.conj(g, a) for g in range(self.n))
            seen |= K
            cl.append(K)
        return cl

    def is_abelian(self):
        return all(self.T[a][b] == self.T[b][a] for a in range(self.n) for b in range(a))

    def subgroups(self):
        if self._sub is not None:
            return self._sub
        cyc = set(self.closure([a]) for a in range(self.n))
        cyc_gens = {}
        for a in range(self.n):
            C = self.closure([a])
            cyc_gens.setdefault(C, a)
        subs = set(cyc) | {frozenset([self.e])}
        frontier = list(subs)
        while frontier:
            new = []
            for H in frontier:
                for C, a in cyc_gens.items():
                    if a in H:
                        continue
                    K = self.closure(list(H) + [a]) if len(H) < 8 else self.closure(self._gens_of(H) + [a])
                    if K not in subs:
                        subs.add(K)
                        new.append(K)
            frontier = new
        self._sub = sorted(subs, key=len)
        return self._sub

    def _gens_of(self, H):
        gens = []
        cur = frozenset([self.e])
        for h in sorted(H, key=lambda x: -self.order(x)):
            if h not in cur:
                gens.append(h)
                cur = self.closure(gens)
                if len(cur) == len(H):
                    break
        return gens

    def gens(self):
        return self._gens_of(frozenset(range(self.n)))


def automorphisms(G, limit=None):
    """All automorphisms of G as tuples phi with phi[x] = image of x."""
    gens = G.gens()
    ords = [G.order(a) for a in range(G.n)]
    # class sizes as an extra invariant
    clsize = [0] * G.n
    for K in G.classes():
        for a in K:
            clsize[a] = len(K)
    cand = [[b for b in range(G.n) if ords[b] == ords[g] and clsize[b] == clsize[g]] for g in gens]
    res = []

    def extend(k, imgs):
        # build partial map on <gens[:k]> ; return dict or None
        phi = {G.e: G.e}
        frontier = [G.e]
        gs = gens[:k]
        im = imgs[:k]
        while frontier:
            new = []
            for x in frontier:
                for g, h in zip(gs, im):
                    y = G.T[x][g]
                    v = G.T[phi[x]][h]
                    if y in phi:
                        if phi[y] != v:
                            return None
                    else:
                        phi[y] = v
                        new.append(y)
            frontier = new
        if len(set(phi.values())) != len(phi):
            return None
        return phi

    def rec(k, imgs):
        if limit is not None and len(res) >= limit:
            return
        if k == len(gens):
            phi = extend(k, imgs)
            if phi is not None and len(phi) == G.n:
                res.append(tuple(phi[x] for x in range(G.n)))
            return
        for b in cand[k]:
            imgs2 = imgs + [b]
            if extend(k + 1, imgs2) is not None:
                rec(k + 1, imgs2)

    rec(0, [])
    return res


class TypeData:
    """Orbit types of G and the action of Aut(G) on them."""

    def __init__(self, G, auts=None, quandle_only=False):
        self.G = G
        n = G.n
        self.Z = G.center()
        subs = G.subgroups()
        self.subs = subs
        sub_index = {H: i for i, H in enumerate(subs)}
        self.sub_index = sub_index
        # conjugacy classes of subgroups: rep and conjugator
        rep = [None] * len(subs)
        conjugator = [None] * len(subs)
        self.sub_reps = []
        for i, H in enumerate(subs):
            if rep[i] is not None:
                continue
            self.sub_reps.append(i)
            for g in range(n):
                K = G.conj_sub(g, H)
                j = sub_index[K]
                if rep[j] is None:
                    rep[j] = i
                    conjugator[j] = G.inv[g]  # conjugator[j] * K * conjugator[j]^-1 = H
        self.rep = rep
        self.conjugator = conjugator
        # types
        self.types = []  # list of (h_index, c)
        self.type_id = {}
        self.Nrep = {}
        self.crep = {}  # (i, c) -> representative c under N(H_i)
        for i in self.sub_reps:
            H = subs[i]
            N = G.normalizer(H)
            C = G.centralizer(H)
            self.Nrep[i] = N
            seen = set()
            for c in sorted(C):
                if c in seen:
                    continue
                orb = set(G.conj(g, c) for g in N)
                seen |= orb
                for d in orb:
                    self.crep[(i, d)] = c
                if quandle_only and c not in H:
                    continue
                self.type_id[(i, c)] = len(self.types)
                self.types.append((i, c))
        HZ = {}
        self.admissible = []
        self.classtype = []
        self.Zin = []
        for (i, c) in self.types:
            H = subs[i]
            hz = frozenset(G.T[h][z] for h in H for z in self.Z)
            NC = frozenset(g for g in self.Nrep[i] if G.T[g][c] == G.T[c][g])
            self.admissible.append(NC == hz)
            self.classtype.append(H == G.centralizer([c]))
            self.Zin.append(self.Z <= H)
        self.auts = auts if auts is not None else automorphisms(G)
        # action of automorphisms on types
        self.perms = []
        for phi in self.auts:
            p = []
            for (i, c) in self.types:
                H2 = frozenset(phi[h] for h in subs[i])
                j = sub_index[H2]
                r = rep[j]
                g = conjugator[j]
                c2 = G.conj(g, phi[c])
                c3 = self.crep[(r, c2)]
                p.append(self.type_id[(r, c3)])
            self.perms.append(tuple(p))
        # inner automorphisms
        inner = set()
        for g in range(n):
            inner.add(tuple(G.conj(g, x) for x in range(n)))
        self.inner = inner
        self.n_out = len(self.auts) // len(inner)
        ident = tuple(range(len(self.types)))
        self.kernel_outer = [phi for phi, p in zip(self.auts, self.perms) if p == ident and phi not in inner]
        # distinct permutations, one per outer class (if kernel of action is Inn)
        self.Gamma = sorted(set(self.perms))

    def zfactor(self, t):
        """|Z : Z cap H| for type t."""
        i, c = self.types[t]
        H = self.subs[i]
        return len(self.Z) // len(self.Z & H)


def center_ok(TD, U):
    """Z -> prod_{t in U} Z/(Z cap H_t) bijective."""
    Z = TD.Z
    prod = 1
    inter = set(Z)
    for t in U:
        H = TD.subs[TD.types[t][0]]
        prod *= len(Z) // len(Z & H)
        inter &= H
    return prod == len(Z) and len(inter) == 1


def core_candidates(TD):
    """All sets U of admissible types with Z not<= H satisfying center_ok."""
    cand = [t for t in range(len(TD.types)) if TD.admissible[t] and not TD.Zin[t]]
    # each member contributes a nontrivial factor, so |U| <= Omega(|Z|)
    z = len(TD.Z)
    om = 0
    k = 2
    while z > 1:
        while z % k == 0:
            z //= k
            om += 1
        k += 1
    out = []
    if center_ok(TD, []):
        out.append(())
    for r in range(1, om + 1):
        for U in itertools.combinations(cand, r):
            if center_ok(TD, U):
                out.append(U)
    return out


def distinguishing_subset(perms, points, rng_tries=2000, exhaustive=True):
    """perms: list of permutations (tuples on range(N)), forming a group, acting on
    'points' (a subset invariant under all perms).  Return a subset A of points
    whose setwise stabiliser in the group is trivial, or None if none exists.
    Requires that the restrictions to 'points' are pairwise distinct (faithful)."""
    pts = list(points)
    nontriv = [p for p in perms if any(p[x] != x for x in pts)]
    if len(nontriv) != len(perms) - 1:
        return None  # not faithful on points (some non-identity acts trivially)
    if not nontriv:
        return set()
    moved = sorted(set(x for p in nontriv for x in pts if p[x] != x))
    for size in (1, 2, 3):
        if len(moved) > 60 and size == 3:
            break
        for A in itertools.combinations(moved, size):
            A = set(A)
            if all(set(p[x] for x in A) != A for p in nontriv):
                return A
    rng = random.Random(1)
    for _ in range(rng_tries):
        A = set(x for x in moved if rng.random() < 0.5)
        if all(set(p[x] for x in A) != A for p in nontriv):
            return A
    if not exhaustive:
        return "unknown"
    # exhaustive backtracking: decide membership along 'moved'
    pos = {x: k for k, x in enumerate(moved)}
    cyc = []
    for p in nontriv:
        cs = []
        seen = set()
        for x in moved:
            if x in seen or p[x] == x:
                continue
            c = [x]
            seen.add(x)
            y = p[x]
            while y != x:
                c.append(y)
                seen.add(y)
                y = p[y]
            cs.append(c)
        cyc.append(cs)
    # for each element, the last position at which all its cycles are decided
    lastpos = [max(pos[x] for c in cs for x in c) for cs in cyc]
    by_last = {}
    for k, l in enumerate(lastpos):
        by_last.setdefault(l, []).append(k)
    assign = {}

    def stabilises(k):
        for c in cyc[k]:
            v = assign[c[0]]
            if any(assign[x] != v for x in c):
                return False
        return True

    def rec(j):
        if j == len(moved):
            return True
        x = moved[j]
        for v in (1, 0):
            assign[x] = v
            if all(not stabilises(k) for k in by_last.get(j, [])):
                if rec(j + 1):
                    return True
        del assign[x]
        return False

    if rec(0):
        return set(x for x in moved if assign[x] == 1)
    return None


def decide(G, quandle_only=False, verbose=False, auts=None):
    """Return (verdict, witness, info).  verdict True: G = Aut(rack); witness = (U, A)."""
    TD = TypeData(G, auts=auts, quandle_only=quandle_only)
    info = {"n_types": len(TD.types), "n_adm": sum(TD.admissible), "out": TD.n_out,
            "outer_trivial_on_types": len(TD.kernel_outer)}
    if TD.kernel_outer:
        return False, None, dict(info, reason="outer automorphism acting trivially on all types"), TD
    Omega = [t for t in range(len(TD.types)) if TD.admissible[t] and TD.Zin[t]]
    cores = core_candidates(TD)
    info["n_core_sets"] = len(cores)
    if not cores:
        return False, None, dict(info, reason="no admissible centre-splitting set U (Theorem 2.2-type)"), TD
    for U in cores:
        Us = set(U)
        stab = [p for p in TD.Gamma if set(p[t] for t in Us) == Us]
        A = distinguishing_subset(stab, Omega)
        if A is not None:
            return True, (U, sorted(A)), dict(info, stab=len(stab)), TD
    return False, None, dict(info, reason="every admissible U has Out-stabiliser without a regular orbit on subsets of Omega"), TD


def build_rack(TD, S):
    """X_S: disjoint union of G/H_t (t in S) with rho(gH) = g c g^-1.
    Returns (points, op) with op[x][y] = x <| y = rho(y).x"""
    G = TD.G
    pts = []  # (t, coset frozenset)
    idx = {}
    for t in S:
        i, c = TD.types[t]
        H = TD.subs[i]
        seen = set()
        for g in range(G.n):
            if g in seen:
                continue
            coset = frozenset(G.T[g][h] for h in H)
            seen |= coset
            idx[(t, coset)] = len(pts)
            pts.append((t, coset, g))
    N = len(pts)
    rho = []
    for (t, coset, g) in pts:
        rho.append(G.conj(g, TD.types[t][1]))
    # action of group element a on point
    def act(a, k):
        t, coset, g = pts[k]
        return idx[(t, frozenset(G.T[a][x] for x in coset))]
    actt = {}
    op = [[None] * N for _ in range(N)]
    for y in range(N):
        a = rho[y]
        if a not in actt:
            actt[a] = [act(a, k) for k in range(N)]
        col = actt[a]
        for x in range(N):
            op[x][y] = col[x]
    return pts, op


def is_rack(op):
    N = len(op)
    for y in range(N):
        if len(set(op[x][y] for x in range(N))) != N:
            return False
    for x in range(N):
        for y in range(N):
            for z in range(N):
                if op[op[x][y]][z] != op[op[x][z]][op[y][z]]:
                    return False
    return True


def rack_automorphisms(op, cap=10 ** 6):
    """Count automorphisms of the rack (X, op) by backtracking with propagation."""
    N = len(op)
    # right translations r_y as tuples
    r = [tuple(op[x][y] for x in range(N)) for y in range(N)]
    rinv = []
    for y in range(N):
        inv = [0] * N
        for x in range(N):
            inv[r[y][x]] = x
        rinv.append(inv)
    # invariant colouring by iterated refinement
    def cyc_type(p):
        seen = set(); ct = []
        for x in range(N):
            if x in seen: continue
            l = 0; y = x
            while y not in seen:
                seen.add(y); y = p[y]; l += 1
            ct.append(l)
        return tuple(sorted(ct))
    col = [hash((cyc_type(r[y]), op[y][y] == y)) for y in range(N)]
    for _ in range(4):
        new = [hash((col[x], tuple(sorted((col[op[x][y]], col[y]) for y in range(N))),
                     tuple(sorted((col[op[y][x]], col[y]) for y in range(N))))) for x in range(N)]
        if len(set(new)) == len(set(col)):
            col = new
            break
        col = new
    count = [0]
    ident = tuple(range(N))
    order = sorted(range(N), key=lambda y: (r[y] == ident, -sum(1 for x in range(N) if r[y][x] != x)))

    def propagate(phi, new):
        # incremental closure under phi(x<|y) = phi(x)<|phi(y) and inverse translations
        dom = [x for x in phi if x != new]
        vals = set(phi.values())
        queue = [new]
        while queue:
            u = queue.pop()
            for w in dom + [u]:
                pairs = ((op[u][w], op[phi[u]][phi[w]]), (op[w][u], op[phi[w]][phi[u]]),
                         (rinv[w][u], rinv[phi[w]][phi[u]]), (rinv[u][w], rinv[phi[u]][phi[w]]))
                for (a, b) in pairs:
                    if a in phi:
                        if phi[a] != b:
                            return False
                    else:
                        if col[a] != col[b] or b in vals:
                            return False
                        phi[a] = b
                        vals.add(b)
                        queue.append(a)
            dom.append(u)
        return True

    def rec(phi):
        if count[0] >= cap:
            return
        if len(phi) == N:
            # verify
            for x in range(N):
                for y in range(N):
                    if phi[op[x][y]] != op[phi[x]][phi[y]]:
                        return
            count[0] += 1
            return
        x = next(k for k in order if k not in phi)
        used = set(phi.values())
        for v in range(N):
            if v in used or col[v] != col[x]:
                continue
            phi2 = dict(phi)
            phi2[x] = v
            if propagate(phi2, x):
                rec(phi2)

    rec({})
    return count[0]


def normal_closure(G, S):
    S = set(S)
    for g in range(G.n):
        S |= {G.conj(g, s) for s in list(S)}
    return G.closure(S)


def witness_set(TD, U, A):
    """S = U + A or U + (Omega - A), whichever makes the rho-values generate G."""
    G = TD.G
    Omega = [t for t in range(len(TD.types)) if TD.admissible[t] and TD.Zin[t]]
    for B in (list(A), [t for t in Omega if t not in set(A)]):
        S = list(U) + B
        if len(normal_closure(G, [TD.types[t][1] for t in S])) == G.n:
            return S
    raise AssertionError("neither A nor its complement generates")
