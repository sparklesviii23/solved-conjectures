"""Validation of the automorphism counter (rack.count_automorphisms).
 1. brute force over all permutations for random augmented racks with <= 7 points;
 2. known values: trivial quandle (n!), dihedral quandle R_n (n*phi(n));
 3. Theorem C prediction |Aut X| = |C| * |Stab_Aut(G)(S)| for random generating data.
Usage: python -I validate.py
"""
import sys, os, random, itertools, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import load_library, automorphisms
from rack import augmented_rack, count_automorphisms, is_rack, is_automorphism
from search import orbit_types
from thmc import type_key

rnd = random.Random(7)
lib = load_library(32)
bad = 0
# 2. known families
for n in range(1, 7):
    R = [[x for y in range(n)] for x in range(n)]
    assert count_automorphisms(R) == math.factorial(n), n
for n in range(3, 13):
    R = [[(2 * y - x) % n for y in range(n)] for x in range(n)]
    phi = sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)
    assert count_automorphisms(R) == n * phi, n
print("known families ok", flush=True)
# 1. brute force
done = 0
for trial in range(400):
    n = rnd.choice([4, 6, 8, 10, 12, 16])
    G = rnd.choice(lib[n])
    types = orbit_types(G)
    k = rnd.randint(1, 3)
    data = rnd.sample(types, min(k, len(types)))
    R, act, d = augmented_rack(G, [(t['K'], t['c']) for t in data])
    if len(R) > 7 or len(R) < 2:
        continue
    assert is_rack(R)
    bf = sum(1 for p in itertools.permutations(range(len(R))) if is_automorphism(R, p))
    c = count_automorphisms(R)
    if bf != c:
        bad += 1
        print("MISMATCH brute", n, bf, c)
    done += 1
print("brute-force comparisons:", done, "mismatches:", bad, flush=True)
# 3. Theorem C prediction
done = 0
for trial in range(300):
    n = rnd.choice([6, 8, 10, 12, 16, 18])
    G = rnd.choice([H for H in lib[n] if not H.is_abelian()])
    types = orbit_types(G)
    k = rnd.randint(1, 4)
    data = rnd.sample(types, min(k, len(types)))
    els = set()
    for t in data:
        els |= {G.conj(g, t['c']) for g in range(G.n)}
    if len(G.closure(els)) != G.n:
        continue
    inter = set(range(G.n))
    for t in data:
        inter &= t['core']
    if len(inter) != 1:
        continue
    R, act, d = augmented_rack(G, [(t['K'], t['c']) for t in data])
    if len(R) > 24:
        continue
    Csize = 1
    for t in data:
        Cc = G.centralizer([t['c']])
        Csize *= len(G.normalizer(t['K']) & Cc) // len(t['K'])
    keys = [type_key(G, t['K'], t['c']) for t in data]
    S = set(keys)
    st = 0
    for th in automorphisms(G):
        img = {type_key(G, [th[x] for x in t['K']], th[t['c']]) for t in data}
        if img == S:
            st += 1
    pred = Csize * st
    if pred > 3000:
        continue
    c = count_automorphisms(R, bound=4 * pred)
    if c != pred:
        bad += 1
        print("MISMATCH thmC", n, pred, c, flush=True)
    else:
        print("  thmC ok: order", n, "points", len(R), "|Aut X| =", c, flush=True)
    done += 1
print("Theorem C comparisons:", done, "mismatches:", bad)
