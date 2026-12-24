# Systematic torus family: for each weight vector w (entries in [-B,B], up to permutation and sign,
# primitive, not constant), f = generic combination of ALL weight-0 monomials of degree d.
# Usage: python gen_tor.py N D B CHARP SEED > file.sing
import sys, itertools, random
from math import gcd
from functools import reduce
n, d, B, ch, seed = map(int, sys.argv[1:6])
random.seed(seed)
names = 'xyzwuv'[:n + 1]
mons = [e for e in itertools.product(range(d + 1), repeat=n + 1) if sum(e) == d]
seen = set()
print('LIB "ana.lib";')
print(f'ring r = {ch},({",".join(names)}),dp;')
k = 0
for w in itertools.product(range(-B, B + 1), repeat=n + 1):
    if len(set(w)) == 1 or reduce(gcd, [abs(a) for a in w]) != 1:
        continue
    # weights matter only up to adding a constant (degree) and scaling; normalise: shift so min = 0
    m0 = min(w)
    ws = tuple(a - m0 for a in w)
    g = reduce(gcd, ws)
    ws = tuple(a // g for a in ws)
    key = min(tuple(sorted(ws)), tuple(sorted(max(ws) - a for a in ws)))
    ms = [e for e in mons if sum(a * b for a, b in zip(w, e)) * 0 == 0 and sum(a * b for a, b in zip(ws, e)) * (n + 1) == sum(ws) * d] if False else None
    # weight-0 condition for the shifted weights: sum ws.e = d * c with c constant -> use original w with sum w.e = 0
    ms = [e for e in mons if sum(a * b for a, b in zip(w, e)) == 0]
    sig = (key, tuple(sorted(tuple(sorted(e)) for e in ms)))
    if len(ms) < n + 1 or sig in seen:
        continue
    seen.add(sig)
    f = '+'.join(f'{random.randint(1, 30000)}*' + '*'.join(f'{names[i]}^{c}' for i, c in enumerate(e) if c) for e in ms)
    print(f'poly f = {f}; ana(f,{n},{d},"T{n}d{d}_w{"_".join(map(str, w))}");')
    k += 1
print('quit;')
sys.stderr.write(f'{k} cases\n')
