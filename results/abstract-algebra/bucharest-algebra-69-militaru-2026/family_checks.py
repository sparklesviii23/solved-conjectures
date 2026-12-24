"""Computer checks of the explicit families of Theorem 9 / Corollary 10 and Theorem 12
(the proofs are in constructions.md; this only tests them on instances).
Usage: python -I family_checks.py
"""
import sys, os, math, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import Group
from names import metacyclic_group
from rack import augmented_rack, count_automorphisms, is_rack, is_quandle


def two_orbit(G, a, b):
    """Theorem 9 quandle: G/<b> (d = conj of b) and the class of a."""
    B = G.closure([b])
    Ca = G.centralizer([a])
    return [(B, b), (Ca, a)]


def check(G, data, label, expect_pts=None):
    R, act, d = augmented_rack(G, data)
    assert is_rack(R) and is_quandle(R)
    c = count_automorphisms(R, bound=G.n)
    ok = (c == G.n) and (expect_pts is None or len(R) == expect_pts)
    print("%-40s |G|=%4d points=%4d |Aut X|=%s %s" % (label, G.n, len(R), c if c <= G.n else '>|G|', 'OK' if ok else 'FAIL'), flush=True)
    return ok


allok = True
# Corollary 10(a): split metacyclic C_m : C_k with r of order k mod m, |G| <= 80
for m in range(3, 41):
    for k in range(2, 81 // m + 1):
        for r in range(2, m):
            if math.gcd(r, m) != 1:
                continue
            o = next(j for j in range(1, m + 1) if pow(r, j, m) == 1)
            if o != k:
                continue
            G = metacyclic_group(m, k, r, 0)
            # a = (1,0) -> index 1*k+0 ; b = (0,1) -> index 1
            a, b = k, 1
            allok &= check(G, two_orbit(G, a, b), "C%d:C%d (r=%d)" % (m, k, r), m + k)
            break  # one r per (m,k) is enough for a check


def heisenberg(p):
    # elements (x,y,z) with (x,y,z)(x',y',z') = (x+x', y+y', z+z'+x*y')
    els = list(itertools.product(range(p), repeat=3))
    idx = {e: i for i, e in enumerate(els)}
    T = [[idx[((x + u) % p, (y + v) % p, (z + w + x * v) % p)] for (u, v, w) in els] for (x, y, z) in els]
    return Group(T), idx


for p in (3, 5):
    G, idx = heisenberg(p)
    allok &= check(G, two_orbit(G, idx[(1, 0, 0)], idx[(0, 1, 0)]), "Heisenberg p=%d" % p, p * p + p)


def dih(dims):
    """Dih(A), A = prod C_d (d odd): elements (v, e), e in {0,1}; s inverts A."""
    vecs = list(itertools.product(*[range(d) for d in dims]))
    els = [(v, e) for e in (0, 1) for v in vecs]
    idx = {x: i for i, x in enumerate(els)}

    def mul(x, y):
        (v, e), (w, f) = x, y
        w2 = tuple((-wi) % d for wi, d in zip(w, dims)) if e else w
        return (tuple((vi + wi) % d for vi, wi, d in zip(v, w2, dims)), (e + f) % 2)
    T = [[idx[mul(x, y)] for y in els] for x in els]
    return Group(T), idx, vecs


def thm12_data(dims):
    G, idx, vecs = dih(dims)
    n = len(dims)
    zero = tuple(0 for _ in dims)
    s = idx[(zero, 1)]
    A = frozenset(idx[(v, 0)] for v in vecs)
    data = [(G.closure([s]), s)]
    E = []
    for i in range(n):
        e = tuple(1 if j == i else 0 for j in range(n))
        E.append(idx[(e, 0)])
        data.append((A, idx[(e, 0)]))
    for j in range(1, n):
        data.append((G.closure(E[:j] + [s]), G.e))
    sigma = idx[(tuple(1 for _ in dims), 0)]
    data.append((G.closure([sigma, s]), G.e))
    return G, data


for dims in [(3, 3), (5, 5), (3, 9), (3, 3, 3), (7, 7), (3, 3, 9), (5, 15)]:
    G, data = thm12_data(dims)
    Aord = math.prod(dims)
    n = len(dims)
    pts = Aord + 2 * n + sum(Aord // math.prod(dims[:j]) for j in range(1, n)) + Aord // dims[-1]
    allok &= check(G, data, "Dih(%s) [Theorem 12]" % "x".join("C%d" % d for d in dims), pts)
print("ALL OK" if allok else "SOME FAILED")
