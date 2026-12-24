"""Independent re-implementation for the second check check of obstruction.md (ALGEBRA-69).

Written from scratch; it does not import obs_core.py, groups.py or rack.py.
Groups are Cayley tables (numpy).  Subgroups are Python int bitmasks.
"""
import itertools
import numpy as np


# ---------------------------------------------------------------- groups
class Grp:
    def __init__(self, T, name=""):
        T = np.asarray(T, dtype=np.int64)
        self.T = T
        self.n = n = T.shape[0]
        self.name = name
        self.e = int(next(i for i in range(n) if all(T[i, j] == j for j in range(n))))
        self.inv = [0] * n
        for i in range(n):
            self.inv[i] = int(np.where(T[i] == self.e)[0][0])
        self.full = (1 << n) - 1
        self._gens = None

    def check_axioms(self):
        T, n = self.T, self.n
        for row in T:
            assert sorted(row.tolist()) == list(range(n))
        for col in T.T:
            assert sorted(col.tolist()) == list(range(n))
        # associativity: (ab)c = a(bc) for all a,b,c
        lhs = T[T, :]                       # lhs[a,b,c] = T[T[a,b], c]
        rhs = T[np.arange(n)[:, None, None], T[None, :, :]]  # T[a, T[b,c]]
        assert (lhs == rhs).all()

    def m(self, a, b):
        return int(self.T[a, b])

    def conj(self, g, x):          # g x g^-1
        return int(self.T[self.T[g, x], self.inv[g]])

    def order(self, x):
        k, y = 1, x
        while y != self.e:
            y = self.m(y, x); k += 1
        return k

    def closure(self, gens):
        """Bitmask of <gens>."""
        seen = {self.e}
        frontier = [self.e]
        gens = list(gens)
        while frontier:
            nf = []
            for x in frontier:
                for g in gens:
                    y = int(self.T[x, g])
                    if y not in seen:
                        seen.add(y); nf.append(y)
            frontier = nf
        mask = 0
        for x in seen:
            mask |= 1 << x
        return mask

    def gens(self):
        if self._gens is None:
            gs, cur = [], 1 << self.e
            # greedy: add the element of largest order not yet in the subgroup
            order = sorted(range(self.n), key=lambda x: -self.order(x))
            for x in order:
                if not (cur >> x) & 1:
                    gs.append(x); cur = self.closure(gs)
                    if cur == self.full:
                        break
            self._gens = gs
        return self._gens

    def elems(self, mask):
        return [i for i in range(self.n) if (mask >> i) & 1]

    def centre(self):
        Z = 0
        for z in range(self.n):
            if all(self.T[z, g] == self.T[g, z] for g in self.gens()):
                Z |= 1 << z
        return Z

    def centraliser_of_set(self, xs):
        C = 0
        for g in range(self.n):
            if all(self.T[g, x] == self.T[x, g] for x in xs):
                C |= 1 << g
        return C

    def conj_mask(self, g, mask):
        out = 0
        for x in self.elems(mask):
            out |= 1 << self.conj(g, x)
        return out

    def normaliser(self, mask):
        gs = self.subgroup_gens(mask)
        N = 0
        for g in range(self.n):
            if all((mask >> self.conj(g, h)) & 1 for h in gs):
                N |= 1 << g
        return N

    def subgroup_gens(self, mask):
        gs, cur = [], 1 << self.e
        for x in self.elems(mask):
            if not (cur >> x) & 1:
                gs.append(x); cur = self.closure(gs)
                if cur == mask:
                    break
        return gs

    def product_mask(self, A, B):
        out = 0
        for a in self.elems(A):
            for b in self.elems(B):
                out |= 1 << int(self.T[a, b])
        return out

    def is_abelian(self):
        gs = self.gens()
        return all(self.T[a, b] == self.T[b, a] for a in gs for b in gs)

    def subgroups(self):
        """All subgroups, as bitmasks (joins of cyclic subgroups)."""
        cyc = set()
        for x in range(self.n):
            cyc.add(self.closure([x]))
        cyc = sorted(cyc, key=lambda m: bin(m).count("1"))
        subs = set(cyc)
        frontier = list(cyc)
        sgens = {m: self.subgroup_gens(m) for m in subs}
        while frontier:
            nf = []
            for H in frontier:
                for C in cyc:
                    if C & ~H:
                        J = self.closure(sgens[H] + sgens[C])
                        if J not in subs:
                            subs.add(J); sgens[J] = self.subgroup_gens(J); nf.append(J)
            frontier = nf
        return sorted(subs, key=lambda m: (bin(m).count("1"), m))


def popc(m):
    return bin(m).count("1")


def group_from_gens(gens, mul, ident):
    """Close a set of hashable generators under mul; return Grp and element list."""
    els = [ident]
    idx = {ident: 0}
    i = 0
    while i < len(els):
        x = els[i]
        for g in gens:
            y = mul(x, g)
            if y not in idx:
                idx[y] = len(els); els.append(y)
        i += 1
    n = len(els)
    T = np.zeros((n, n), dtype=np.int64)
    for a in range(n):
        for b in range(n):
            T[a, b] = idx[mul(els[a], els[b])]
    return Grp(T), els, idx


def direct_product(G1, G2):
    n1, n2 = G1.n, G2.n
    T = np.zeros((n1 * n2, n1 * n2), dtype=np.int64)
    for a1 in range(n1):
        for a2 in range(n2):
            for b1 in range(n1):
                T[a1 * n2 + a2, b1 * n2: (b1 + 1) * n2] = G1.T[a1, b1] * n2 + G2.T[a2, :]
    return Grp(T)


def cyclic(n):
    return Grp([[(a + b) % n for b in range(n)] for a in range(n)])


# -------------------------------------------------- matrix helpers (mod p)
def matmul(A, B, p):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))


def matvec(A, v, p):
    return tuple(sum(A[i][k] * v[k] for k in range(2)) % p for i in range(2))


def affine_group(mats, p):
    """V x| <mats>, V = F_p^2; element (M, b) is v -> M v + b."""
    I = ((1, 0), (0, 1))

    def mul(x, y):
        (M, b), (N, c) = x, y
        Mc = matvec(M, c, p)
        return (matmul(M, N, p), ((Mc[0] + b[0]) % p, (Mc[1] + b[1]) % p))
    gens = [(M, (0, 0)) for M in mats] + [(I, (1, 0))]
    return group_from_gens(gens, mul, (I, (0, 0)))


def q8_mats(p):
    i = ((0, p - 1), (1, 0))
    for a in range(p):
        for b in range(p):
            if (a * a + b * b + 1) % p == 0:
                j = ((a, b), (b, (-a) % p))
                return i, j
    raise ValueError


# ---------------------------------------------------------------- types
class TypeData:
    """Conjugacy classes of pairs (H, c), c in C_G(H); admissibility; Aut action helper."""

    def __init__(self, G, subs=None, lazy=False):
        self.lazy = lazy
        self.G = G
        self.Z = G.centre()
        subs = subs if subs is not None else G.subgroups()
        self.subs = subs
        # conjugacy classes of subgroups
        seen = set()
        self.sub_classes = []
        for H in subs:
            if H in seen:
                continue
            orb = {H}
            fr = [H]
            while fr:
                nf = []
                for K in fr:
                    for g in G.gens():
                        L = G.conj_mask(g, K)
                        if L not in orb:
                            orb.add(L); nf.append(L)
                fr = nf
            seen |= orb
            self.sub_classes.append((H, sorted(orb)))
        self.types = []          # (H, c, admissible)
        self.key = {}            # (Hmask, c) -> type index, all conjugates
        for H, orb in self.sub_classes:
            Hg = G.subgroup_gens(H)
            CH = G.centraliser_of_set(Hg) if Hg else G.full
            NH = G.normaliser(H)
            HZ = G.product_mask(H, self.Z)
            Nl = G.elems(NH)
            done = 0
            for c in G.elems(CH):
                if (done >> c) & 1:
                    continue
                cl = 0
                for g in Nl:
                    cl |= 1 << G.conj(g, c)
                done |= cl
                Cc = G.centraliser_of_set([c])
                adm = (NH & Cc) == HZ
                t = len(self.types)
                self.types.append((H, c, adm))
                # register all G-conjugates
                if not lazy:
                    for g in range(G.n):
                        self.key[(G.conj_mask(g, H), G.conj(g, c))] = t
        self.adm = [t for t, (H, c, a) in enumerate(self.types) if a]
        self.Omega = [t for t in self.adm if (self.types[t][0] & self.Z) == self.Z]
        self.Ucand = [t for t in self.adm if (self.types[t][0] & self.Z) != self.Z]

    def build_keys(self):
        G = self.G
        if self.key:
            return
        for t, (H, c, _) in enumerate(self.types):
            for g in range(G.n):
                self.key[(G.conj_mask(g, H), G.conj(g, c))] = t

    def image_type(self, alpha, t):
        if not self.key:
            self.build_keys()
        """alpha: list, automorphism of G as permutation of elements."""
        H, c, _ = self.types[t]
        aH = 0
        for h in self.G.elems(H):
            aH |= 1 << alpha[h]
        return self.key[(aH, alpha[c])]

    def Z_families(self):
        """All sets of distinct subgroups K = Z∩H (H from U-candidates) with Z -> prod Z/K bijective."""
        Z = self.Z
        zs = popc(Z)
        Ks = sorted({self.types[t][0] & Z for t in self.Ucand})
        res = []

        def rec(start, chosen, prod, inter):
            if prod == zs:
                if inter == (1 << self.G.e):
                    res.append(list(chosen))
                return
            for i in range(start, len(Ks)):
                K = Ks[i]
                idx = zs // popc(K)
                if zs % (prod * idx) == 0:
                    rec(i + 1, chosen + [K], prod * idx, inter & K)
        if zs == 1:
            return [[]]
        rec(0, [], 1, Z)
        return res


# ------------------------------------------------------------- automorphisms
def automorphisms(G, want_all=True):
    """All automorphisms of G as element permutations (lists).  Images of a generating set
    are enumerated, filtered by element order, and extended along the Cayley graph."""
    n = G.n
    orders = [G.order(x) for x in range(n)]
    from collections import Counter
    oc = Counter(orders)
    gens = G.gens()
    best = None
    for a in range(n):
        for b in range(a + 1, n):
            cost = oc[orders[a]] * oc[orders[b]]
            if best is not None and cost >= best[0]:
                continue
            if G.closure([a, b]) == G.full:
                best = (cost, [a, b])
    if best is not None:
        gens = best[1]
    cands = [[y for y in range(n) if orders[y] == orders[g]] for g in gens]
    # BFS spanning tree from e by right multiplication by generators
    parent = {G.e: None}
    order_list = [G.e]
    i = 0
    while i < len(order_list):
        x = order_list[i]
        for k, g in enumerate(gens):
            y = int(G.T[x, g])
            if y not in parent:
                parent[y] = (x, k); order_list.append(y)
        i += 1
    edges = [(x, k, int(G.T[x, g])) for x in range(n) for k, g in enumerate(gens)]
    auts = []
    for imgs in itertools.product(*cands):
        phi = [None] * n
        phi[G.e] = G.e
        for y in order_list[1:]:
            x, k = parent[y]
            phi[y] = int(G.T[phi[x], imgs[k]])
        ok = True
        for x, k, y in edges:
            if phi[y] != G.T[phi[x], imgs[k]]:
                ok = False; break
        if ok and len(set(phi)) == n:
            auts.append(phi)
    return auts


def inner_auts(G):
    out = set()
    for g in range(G.n):
        out.add(tuple(G.conj(g, x) for x in range(G.n)))
    return out


# ------------------------------------------------------------------ racks
def build_rack(G, TD, S):
    """X_S = disjoint union of G/H_t, rho(gH) = g c g^-1, x<|y = rho(y).x.
    Returns (op, act, rho) with op[x][y] = x<|y, act[g][x] = g.x, rho[x] in G."""
    pts = []          # (t, coset mask)
    act_rows = []
    rho = []
    offset = 0
    labels_all = []
    for t in S:
        H, c, _ = TD.types[t]
        lab = [-1] * G.n
        reps = []
        for g in range(G.n):
            if lab[g] == -1:
                k = len(reps); reps.append(g)
                for h in G.elems(H):
                    lab[int(G.T[g, h])] = k
        labels_all.append((offset, lab, reps, c))
        for r in reps:
            rho.append(G.conj(r, c))
        offset += len(reps)
    m = offset
    act = np.zeros((G.n, m), dtype=np.int64)
    for (off, lab, reps, c) in labels_all:
        for k, r in enumerate(reps):
            for g in range(G.n):
                act[g, off + k] = off + lab[int(G.T[g, r])]
    op = np.zeros((m, m), dtype=np.int64)
    for y in range(m):
        op[:, y] = act[rho[y], :]
    return op, act, rho


def is_rack(op):
    m = op.shape[0]
    for y in range(m):
        if sorted(op[:, y].tolist()) != list(range(m)):
            return False
    # (x<|y)<|z == (x<|z)<|(y<|z)
    lhs = op[op[:, :, None], np.arange(m)[None, None, :]]       # lhs[x,y,z] = op[op[x,y], z]
    xz = op[:, None, :].repeat(m, axis=1)                         # op[x,z]
    yz = op[None, :, :].repeat(m, axis=0)                         # op[y,z]
    rhs = op[xz, yz]
    return bool((lhs == rhs).all())


def rack_closure(op, gens):
    S = set(gens)
    fr = list(S)
    while fr:
        nf = []
        cur = list(S)
        for x in fr:
            for y in cur:
                for z in (int(op[x, y]), int(op[y, x])):
                    if z not in S:
                        S.add(z); nf.append(z)
        fr = nf
    return S


def rack_automorphisms_count(op, limit=None):
    """Count bijections phi with phi(x<|y) = phi(x)<|phi(y), by backtracking over images of a
    rack-generating set, with invariant filtering.  Independent of any group data."""
    m = op.shape[0]
    # invariants: cycle type of r_x, whether x<|x == x, order of kink
    inv = []
    for x in range(m):
        col = op[:, x].tolist()
        seen, cyc = [False] * m, []
        for s in range(m):
            if not seen[s]:
                L, u = 0, s
                while not seen[u]:
                    seen[u] = True; u = col[u]; L += 1
                cyc.append(L)
        fixself = int(op[x, x] == x)
        row = op[x, :].tolist()
        inv.append((tuple(sorted(cyc)), fixself, len(set(row))))
    # generating set, greedy
    gens, cl = [], set()
    csize = [sum(1 for y in range(m) if inv[y] == inv[x]) for x in range(m)]
    while len(cl) < m:
        best = None
        for x in range(m):
            if x in cl:
                continue
            c2 = rack_closure(op, gens + [x])
            key = (len(c2), -csize[x])
            if best is None or key > best[0]:
                best = (key, x, c2)
        gens.append(best[1]); cl = best[2]
    cands = [[y for y in range(m) if inv[y] == inv[g]] for g in gens]
    count = 0

    def extend(phi, used, newpts):
        # propagate phi on closure; phi dict, used set of images
        dom = list(phi.keys())
        work = list(newpts)
        while work:
            x = work.pop()
            for y in list(phi.keys()):
                for (a, b) in ((x, y), (y, x)):
                    z = int(op[a, b]); w = int(op[phi[a], phi[b]])
                    if z in phi:
                        if phi[z] != w:
                            return False
                    else:
                        if w in used:
                            return False
                        phi[z] = w; used.add(w); work.append(z)
        return True

    def rec(i, phi, used):
        nonlocal count
        if i == len(gens):
            if len(phi) == m:
                count += 1
            return
        g = gens[i]
        if g in phi:
            rec(i + 1, phi, used); return
        for y in cands[i]:
            if y in used:
                continue
            p2, u2 = dict(phi), set(used)
            p2[g] = y; u2.add(y)
            if extend(p2, u2, [g]):
                rec(i + 1, p2, u2)
                if limit is not None and count > limit:
                    return
    rec(0, {}, set())
    return count


class TooMany(Exception):
    pass


def automorphisms_bt(G, limit=None):
    """All automorphisms by backtracking over images of a generating set; after each new
    generator the partial map on the generated subgroup is extended and checked."""
    gens = G.gens()
    n = G.n
    orders = [G.order(x) for x in range(n)]
    out = []

    def extend(phi, gl, il):
        # phi: dict on subgroup <gl>; extend by BFS with right multiplication by generators
        phi = dict(phi)
        frontier = list(phi.keys())
        while frontier:
            nf = []
            for x in frontier:
                for g, h in zip(gl, il):
                    y = int(G.T[x, g]); w = int(G.T[phi[x], h])
                    if y in phi:
                        if phi[y] != w:
                            return None
                    else:
                        phi[y] = w; nf.append(y)
            frontier = nf
        if len(set(phi.values())) != len(phi):
            return None
        # homomorphism check on the subgroup (closure under right mult by gens suffices
        # together with the check above for all elements reached)
        for x in phi:
            for g, h in zip(gl, il):
                if phi[int(G.T[x, g])] != G.T[phi[x], h]:
                    return None
        return phi

    def rec(i, phi, il):
        if i == len(gens):
            if len(phi) == n:
                out.append([phi[x] for x in range(n)])
                if limit is not None and len(out) > limit:
                    raise TooMany()
            return
        g = gens[i]
        for y in range(n):
            if orders[y] != orders[g] or y in phi.values() and False:
                continue
            p2 = extend(phi, gens[:i + 1], il + [y])
            if p2 is not None:
                rec(i + 1, p2, il + [y])
    rec(0, {G.e: G.e}, [])
    return out
