# Focused torus search in P^3: weight vectors whose extreme coordinate points carry quasi-homogeneous
# singularities with large Milnor number (Milnor-Orlik formula), filtered by the necessary bound
# tau >= Hs_d + T - 2d + 1 for a violation with mdr = 1 (see result.md, Lemma B).
# Usage: python gen_qh.py D B CHARP SEED > file.sing
import sys, itertools, random
from fractions import Fraction as Fr
d, B, ch, seed = map(int, sys.argv[1:5])
random.seed(seed)
n = 3
names = 'xyzw'
mons = [e for e in itertools.product(range(d + 1), repeat=4) if sum(e) == d]

def hs(n, d):
    c = [1]
    for _ in range(n + 1):
        new = [0] * (len(c) + d - 2)
        for i, a in enumerate(c):
            for j in range(d - 1):
                new[i + j] += a
        c = new
    return c
Hs = hs(n, d)
T = (n + 1) * (d - 2)
bound = Hs[d] + T - 2 * d + 1

def mu_at(w, i):
    # local weights at coordinate point e_i: w_j - w_i, degree -w_i * d (all must be > 0)
    lw = [w[j] - w[i] for j in range(4) if j != i]
    D = -w[i] * d
    if D <= 0 or min(lw) <= 0:
        return 0
    m = Fr(1)
    for a in lw:
        m *= Fr(D, a) - 1
    return m if m.denominator == 1 and m > 0 else 0

seen = set(); out = []
for w in itertools.product(range(-B, B + 1), repeat=4):
    if len(set(w)) < 4:
        continue
    ms = [e for e in mons if sum(a * b for a, b in zip(w, e)) == 0]
    if len(ms) < 4:
        continue
    key = tuple(sorted(tuple(sorted(e)) for e in ms))
    if key in seen:
        continue
    seen.add(key)
    imin = w.index(min(w)); imax = w.index(max(w))
    w2 = [-a for a in w]
    m = mu_at(w, imin) + mu_at(w2, imax)
    if m >= bound:
        out.append((w, ms, m))
print('LIB "ana.lib";')
print(f'ring r = {ch},({",".join(names)}),dp;')
k = 0
for w, ms, m in out:
    for rep in range(3):
        sub = ms if rep == 0 else random.sample(ms, random.randint(4, len(ms)))
        f = '+'.join(f'{random.randint(1, 30000)}*' + '*'.join(f'{names[i]}^{c}' for i, c in enumerate(e) if c) for e in sub)
        print(f'poly f = {f}; ana(f,3,{d},"QH{d}_w{"_".join(map(str, w))}_m{m}_r{rep}");')
        k += 1
print('quit;')
sys.stderr.write(f'd={d} bound={bound} weight vectors kept={len(out)} cases={k}\n')
