"""Human-readable descriptions of small groups (structure only; labels are local).

describe(G): direct-product decomposition; abelian invariants; metacyclic
presentations <a,b | a^m, b^k = a^s, b a b^-1 = a^r> with standard names
(D_2m dihedral of order 2m, Dic_n of order 4n, Q_2^j, SD_2^j, M_2^j), A4,
SL(2,3), S4, else a split extension N:H, else "nonsplit".
Subscripts are ORDERS except Dic_n (order 4n, as in the source paper).
"""
import itertools
from functools import lru_cache
from groups import Group, is_isomorphic


def subgroup_group(G, S):
    S = sorted(S)
    idx = {s: i for i, s in enumerate(S)}
    return Group([[idx[G.T[a][b]] for b in S] for a in S])


def normal_subgroups(G):
    return [H for H in G.subgroups() if all(G.conj(g, h) in H for g in G.gens() for h in H)]


def abelian_invariants(G):
    # primary decomposition via counts of elements of order dividing p^k
    n = G.n
    ords = G.orders()
    from groups import primes
    inv = []
    for p in primes(n):
        # number of elements with order dividing p^k
        k = 1
        counts = [1]
        while True:
            c = sum(1 for o in ords if (p ** k) % o == 0)
            counts.append(c)
            if c == counts[-2] and k > 1:
                break
            if c == max(1, len([o for o in ords if o % p == 0 or o == 1])) and False:
                break
            k += 1
            if k > 10:
                break
        # counts[k] = p^{sum min(k, e_i)}
        import math
        logs = [round(math.log(c, p)) for c in counts]
        # number of cyclic factors of exponent >= k is logs[k]-logs[k-1]
        ge = [logs[i] - logs[i - 1] for i in range(1, len(logs))]
        ge.append(0)
        for e in range(1, len(ge)):
            num = ge[e - 1] - ge[e]
            inv += [p ** e] * num
    return sorted(inv)


def abelian_name(G):
    inv = abelian_invariants(G)
    if not inv:
        return "1"
    # convert to invariant factor-ish readable form: group equal primes
    from collections import Counter
    c = Counter(inv)
    parts = []
    for q in sorted(c):
        parts.append("C%d" % q if c[q] == 1 else "C%d^%d" % (q, c[q]))
    return "x".join(parts)


def direct_decomposition(G):
    if G.n == 1:
        return None
    Ns = normal_subgroups(G)
    for A in sorted(Ns, key=len):
        if len(A) in (1, G.n):
            continue
        for B in Ns:
            if len(A) * len(B) == G.n and len(A & B) == 1:
                if all(G.T[a][b] == G.T[b][a] for a in A for b in B):
                    return A, B
    return None


def metacyclic_group(m, k, r, s):
    n = m * k
    T = [[0] * n for _ in range(n)]
    rp = [pow(r, j, m) for j in range(k)]
    for i in range(m):
        for j in range(k):
            for i2 in range(m):
                for j2 in range(k):
                    x = (i + rp[j] * i2) % m
                    y = j + j2
                    if y >= k:
                        y -= k
                        x = (x + s) % m
                    T[i * k + j][i2 * k + j2] = x * k + y
    return Group(T)


def metacyclic_name(m, k, r, s):
    r %= m
    if k == 2 and s == 0 and r == m - 1:
        return "D%d" % (2 * m)
    if k == 2 and r == m - 1 and m % 2 == 0 and s == m // 2:
        q = 2 * m
        if q & (q - 1) == 0:
            return "Q%d" % q
        return "Dic%d" % (m // 2)
    if k == 2 and s == 0 and m & (m - 1) == 0 and m >= 8 and r == m // 2 - 1:
        return "SD%d" % (2 * m)
    if k == 2 and s == 0 and m & (m - 1) == 0 and m >= 4 and r == m // 2 + 1:
        return "M%d" % (2 * m)
    if s == 0:
        return "C%d:C%d(r=%d)" % (m, k, r)
    return "<a,b|a^%d,b^%d=a^%d,bab^-1=a^%d>" % (m, k, s, r)


def metacyclic_candidates(n):
    out = []
    for m in sorted([d for d in range(2, n + 1) if n % d == 0], reverse=True):
        k = n // m
        if k < 2:
            continue
        for s in range(0, m):
            for r in range(1, m):
                from math import gcd
                if gcd(r, m) != 1 or pow(r, k, m) != 1 or (r * s - s) % m != 0:
                    continue
                if s != 0 and m % (m // __import__('math').gcd(m, s)) != 0:
                    continue
                out.append((m, k, r, s))
    # prefer split (s=0)
    out.sort(key=lambda t: (t[3] != 0, -t[0], t[3], t[2]))
    return out


def special_groups(n):
    res = []
    if n == 12:
        # A4 as even permutations of 4 points
        res.append(("A4", perm_group_table(4, even=True)))
    if n == 24:
        res.append(("S4", perm_group_table(4)))
        res.append(("SL(2,3)", sl23()))
    return res


def perm_group_table(d, even=False):
    perms = []
    for p in itertools.permutations(range(d)):
        if even:
            inv = sum(1 for i in range(d) for j in range(i + 1, d) if p[i] > p[j])
            if inv % 2:
                continue
        perms.append(p)
    idx = {p: i for i, p in enumerate(perms)}
    return Group([[idx[tuple(a[b[x]] for x in range(d))] for b in perms] for a in perms])


def sl23():
    mats = []
    for a, b, c, d in itertools.product(range(3), repeat=4):
        if (a * d - b * c) % 3 == 1:
            mats.append((a, b, c, d))
    idx = {m: i for i, m in enumerate(mats)}

    def mm(x, y):
        a, b, c, d = x
        e, f, g, h = y
        return ((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)
    return Group([[idx[mm(x, y)] for y in mats] for x in mats])


_cache = {}


def describe(G):
    key = id(G)
    if key in _cache:
        return _cache[key]
    name = _describe(G)
    _cache[key] = name
    return name


def _describe(G):
    if G.n == 1:
        return "1"
    if G.is_abelian():
        return abelian_name(G)
    d = direct_decomposition(G)
    if d is not None:
        A, B = d
        nA = _describe(subgroup_group(G, A))
        nB = _describe(subgroup_group(G, B))
        return "x".join(sorted([nA, nB], key=lambda s: (len(s), s)))
    if G.n == 16 and len(G.center()) == 4:
        Zg = subgroup_group(G, G.center())
        ismeta = any(is_isomorphic(G, metacyclic_group(*t)) for t in metacyclic_candidates(16)
                     if metacyclic_group(*t).fingerprint() == G.fingerprint())
        if not ismeta:
            return "C4oD8" if not all(o <= 2 for o in Zg.orders()) else "C2^2:C4"
    for nm, H in special_groups(G.n):
        if is_isomorphic(G, H):
            return nm
    fp = G.fingerprint()
    for (m, k, r, s) in metacyclic_candidates(G.n):
        H = metacyclic_group(m, k, r, s)
        if H.fingerprint() == fp and is_isomorphic(G, H):
            return metacyclic_name(m, k, r, s)
    # split extension N:H with N normal, H a complement
    Ns = normal_subgroups(G)
    for N in sorted(Ns, key=lambda s: -len(s)):
        if len(N) in (1, G.n):
            continue
        for H in G.subgroups():
            if len(H) * len(N) == G.n and len(H & N) == 1:
                return "(%s):(%s)" % (_describe(subgroup_group(G, N)), _describe(subgroup_group(G, H)))
    return "nonsplit[|Z|=%d,|G'|=%d]" % (len(G.center()), len(G.derived()))
