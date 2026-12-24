"""Extra checks for obstruction.md.
 1. Groups of order p^3 (p = 3, 5): Heisenberg group with the explicit rack
    G/<h> + class of w (p^2 + p points); M_{p^3} with G/<b> + class of a
    (p^2 + p points); brute-force |Aut|.
 2. Cyclic-intersection obstruction for Q8 x C8, Q16 x C4, Q8 x C4 x C2 (Corollary 7).
 3. F_5^2:Q8: the scalar automorphism v -> 2v is outer, class-preserving and fixes
    every admissible type.
 4. Invariants that identify the failing groups of order 32 inside the library.
Usage: python -I obs_extra.py"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_groups import *
from collections import Counter

def heis(p):
    els = list(itertools.product(range(p), repeat=3))  # (x,y,t) ~ [[1,x,t],[0,1,y],[0,0,1]]
    idx = {e: i for i, e in enumerate(els)}
    def mul(a, b):
        return ((a[0] + b[0]) % p, (a[1] + b[1]) % p, (a[2] + b[2] + a[0] * b[1]) % p)
    return Grp([[idx[mul(a, b)] for b in els] for a in els], "Heis%d" % p), els, idx

def mp3(p):
    # a^(p^2) = b^p = 1, b a b^-1 = a^(1+p); elements a^i b^j, i mod p^2, j mod p
    q = p * p
    els = [(i, j) for i in range(q) for j in range(p)]
    idx = {e: k for k, e in enumerate(els)}
    def mul(x, y):
        # a^i b^j a^k b^l = a^(i + k(1+p)^j) b^(j+l)
        i, j = x; k, l = y
        return ((i + k * pow(1 + p, j, q)) % q, (j + l) % p)
    return Grp([[idx[mul(a, b)] for b in els] for a in els], "M%d^3" % p), els, idx

def explicit_rack(G, types):
    """types: list of (H as frozenset, c)."""
    TDl = type("TDl", (), {})()
    TDl.G = G
    TDl.subs = [H for H, c in types]
    TDl.types = [(k, c) for k, (H, c) in enumerate(types)]
    return build_rack(TDl, list(range(len(types))))

for p in (3, 5):
    G, els, idx = heis(p)
    h = idx[(1, 0, 0)]; w = idx[(0, 1, 0)]
    H = G.closure([h]); C = G.centralizer([w])
    pts, op = explicit_rack(G, [(H, h), (C, w)])
    print("Heisenberg p=%d: rack on %d points, quandle=%s, |Aut| = %d (|G| = %d)" % (
        p, len(op), all(op[x][x] == x for x in range(len(op))), rack_automorphisms(op, cap=2 * G.n + 1), G.n), flush=True)
    G, els, idx = mp3(p)
    a = idx[(1, 0)]; b = idx[(0, 1)]; z = idx[(p, 0)]
    pts, op = explicit_rack(G, [(G.closure([b]), b), (G.centralizer([a]), a)])
    print("M_{p^3} p=%d: rack on %d points, quandle=%s, |Aut| = %d (|G| = %d)" % (
        p, len(op), all(op[x][x] == x for x in range(len(op))), rack_automorphisms(op, cap=2 * G.n + 1), G.n), flush=True)

from obs_cyclic_obstruction import cyclic_obstruction
Q8 = dicyclic(2); Q16 = dicyclic(4)
for G in (direct_product(Q8, cyclic(8)), direct_product(Q16, cyclic(4)), direct_product(direct_product(Q8, cyclic(4)), cyclic(2))):
    print(G.name, "order", G.n, "cyclic-intersection obstruction:", cyclic_obstruction(G), flush=True)

G, pts = mat_group(q8_in_sl2(5), 5)
# the scalar map v -> 2v conjugates the affine group: x -> A x + b  maps to x -> A x + 2b
pidx = {v: i for i, v in enumerate(itertools.product(range(5), repeat=2))}
plist = list(itertools.product(range(5), repeat=2))
s = [pidx[((2 * v[0]) % 5, (2 * v[1]) % 5)] for v in plist]
sinv = [0] * 25
for i, j in enumerate(s): sinv[j] = i
elidx = {e: i for i, e in enumerate(pts)}
sigma = [elidx[tuple(s[e[sinv[x]]] for x in range(25))] for e in pts]
assert sorted(sigma) == list(range(G.n)) and all(sigma[G.m(a, b)] == G.m(sigma[a], sigma[b]) for a in range(G.n) for b in range(G.n))
inner = {tuple(G.conj(g, x) for x in range(G.n)) for g in range(G.n)}
print("F5^2:Q8: sigma automorphism:", True, " inner:", tuple(sigma) in inner,
      " class-preserving:", all(sigma[x] in K for K in G.classes() for x in K))
TD = TypeData(G)
k = TD.auts.index(tuple(sigma))
perm = TD.perms[k]
Om = [t for t in range(len(TD.types)) if TD.admissible[t]]
print("   sigma fixes every admissible type:", all(perm[t] == t for t in Om),
      "; moves some non-admissible type:", any(perm[t] != t for t in range(len(TD.types))), flush=True)

# 4. invariants of the failing groups of order 32
lib = [(n, k, G) for (n, k, G) in library(32) if n == 32]
def inv(G):
    Z = G.center()
    der = G.closure([G.m(G.m(a, b), G.m(G.inv[a], G.inv[b])) for a in range(G.n) for b in range(G.n)])
    return (len(Z), tuple(sorted(Counter(G.order(a) for a in range(G.n)).items())), len(der),
            tuple(sorted(Counter(G.order(a) for a in Z).items())), len(G.classes()))
fps = Counter(inv(G) for (n, k, G) in lib)
for (n, k, G) in lib:
    if k in (12, 30, 33, 40, 41, 44, 45, 46, 50):
        f = inv(G)
        print("32_%d |Z|=%d element orders %s |G'|=%d Z orders %s #classes=%d unique-in-library=%s" % ((k,) + f + (fps[f] == 1,)))
