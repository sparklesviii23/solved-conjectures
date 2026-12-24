# Structured families of simplicial complexes, printed as "n facet_hex ..." lines for `sdm batch`.
# Replay: python -I families.py > logs/families.in
import itertools, sys

def mask(S): return sum(1 << v for v in S)
def line(n, facets): return "%d %s" % (n, " ".join("%x" % mask(F) for F in facets))
def maximal(fs):
    fs = [frozenset(f) for f in fs]; fs = list(set(fs))
    return [f for f in fs if not any(f < g for g in fs)]
out = []

# 1. boundary complexes of cyclic polytopes C(n,d) (Gale evenness), n<=12
for n in range(6, 13):
    for d in range(3, n - 1):
        fac = []
        for S in itertools.combinations(range(n), d):
            Sset = set(S); ok = True
            for i in range(n):
                for j in range(i + 1, n):
                    if i in Sset or j in Sset: continue
                    # vertices of S strictly between i and j must be even in number
                    if sum(1 for v in S if i < v < j) % 2: ok = False
            if ok: fac.append(S)
        if 2 ** n <= 4096 and len(fac) > 0: out.append(("cyclic C(%d,%d)" % (n, d), n, fac))

# 2. matroid independence complexes
def matroid_from_rank(E, rank):
    return [B for B in itertools.combinations(E, rank)]
def graphic(edges):
    m = len(edges); fac = []
    def forest(S):
        par = {}
        def f(x):
            while par.get(x, x) != x: x = par[x]
            return x
        for e in S:
            a, b = edges[e]; ra, rb = f(a), f(b)
            if ra == rb: return False
            par[ra] = rb
        return True
    ind = [S for r in range(m + 1) for S in itertools.combinations(range(m), r) if forest(S)]
    return maximal(ind)
K4 = list(itertools.combinations(range(4), 2))
K5 = list(itertools.combinations(range(5), 2))
K33 = [(a, b) for a in range(3) for b in range(3, 6)]
W4 = [(0, i) for i in range(1, 5)] + [(1, 2), (2, 3), (3, 4), (4, 1)]
for name, E in [("M(K4)", K4), ("M(K5)", K5), ("M(K33)", K33), ("M(W4)", W4), ("M(K4+pendant)", K4 + [(3, 4), (4, 5)])]:
    fac = graphic(E); out.append((name, len(E), fac))
# matroid duals (bases complements) and Alexander duals are produced by sdm itself only for random; add duals here
def dual_bases(n, fac): return [tuple(sorted(set(range(n)) - set(F))) for F in fac]
for name, n, fac in list(out):
    if name.startswith("M("): out.append((name + "*", n, dual_bases(n, fac)))
# Fano, AG(3,2) (8 points, rank 4: bases = 4-sets not among the 14 affine planes)
fano_lines = [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
out.append(("Fano", 7, [B for B in itertools.combinations(range(7), 3) if B not in fano_lines]))
pts = list(range(8)); vec = lambda i: (i & 1, i >> 1 & 1, i >> 2 & 1)
planes = set()
for S in itertools.combinations(pts, 4):
    x = [0, 0, 0]
    for i in S: x = [a ^ b for a, b in zip(x, vec(i))]
    if x == [0, 0, 0]: planes.add(S)
out.append(("AG(3,2)", 8, [B for B in itertools.combinations(pts, 4) if B not in planes]))
# uniform-like: skeleta of cross polytope boundary on 2m vertices
for m in range(3, 6):
    n = 2 * m; cross = [tuple(2 * i + c[i] for i in range(m)) for c in itertools.product((0, 1), repeat=m)]
    for d in range(2, m + 1):
        fac = maximal([S for F in cross for S in itertools.combinations(F, d)])
        out.append(("cross(%d) %d-skel" % (m, d - 1), n, fac))
# 3. triangulated surfaces: 7-vertex torus, 6-vertex RP2 (+ cone), 8-vertex: suspension of hexagon etc.
T7 = [((i) % 7, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [((i) % 7, (i + 2) % 7, (i + 3) % 7) for i in range(7)]
out.append(("torus T7", 7, T7))
RP2 = [(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,2,4),(2,3,5),(3,4,1),(4,5,2),(5,1,3)]
out.append(("RP2_6", 6, RP2))
out.append(("RP2_6 * point", 7, [F + (6,) for F in RP2]))
out.append(("RP2_6 * edge", 8, [F + (6, 7) for F in RP2]))
out.append(("RP2_6 * 2 points", 8, [F + (6,) for F in RP2] + [F + (7,) for F in RP2]))
out.append(("T7 * point", 8, [F + (7,) for F in T7]))
out.append(("T7 + isolated vertex", 8, T7 + [(7,)]))
# 4. squarefree Veronese complexes (skeleta) and their joins
for n in range(6, 12):
    for d in range(1, n):
        out.append(("skel n=%d size=%d" % (n, d), n, list(itertools.combinations(range(n), d))))
# 5. disjoint unions / joins of skeleta (sums of Veronese ideals in disjoint variables)
for a in range(2, 7):
    for b in range(2, 7):
        if a + b > 11: continue
        for d1 in range(1, a):
            for d2 in range(1, b):
                fac = [S + tuple(a + x for x in T) for S in itertools.combinations(range(a), d1) for T in itertools.combinations(range(b), d2)]
                out.append(("join skel(%d,%d)*skel(%d,%d)" % (a, d1, b, d2), a + b, fac))
def alexander_dual(n, fac):
    full = (1 << n) - 1
    D = set()
    for F in fac:
        f = mask(F); sub = f
        while True:
            D.add(sub)
            if sub == 0: break
            sub = (sub - 1) & f
    Dv = [full & ~T for T in range(1 << n) if T not in D]
    Dvs = set(Dv)
    facets = [T for T in Dv if not any((T | 1 << v) in Dvs for v in range(n) if not T >> v & 1)]
    return [[v for v in range(n) if T >> v & 1] for T in facets]
for name, n, fac in list(out):
    if n <= 12: out.append((name + " [Alexander dual]", n, alexander_dual(n, fac)))
for name, n, fac in out:
    if n <= 12: print(line(n, fac))
sys.stderr.write("%d complexes\n" % len(out))
open(sys.argv[1] if len(sys.argv) > 1 else "/dev/null", "w").write("\n".join("%s\t%s" % (nm, line(n, f)) for nm, n, f in out if n <= 12) + "\n")
