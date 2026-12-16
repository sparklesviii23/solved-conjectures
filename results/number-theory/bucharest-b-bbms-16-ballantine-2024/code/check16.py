# Replay: python3 -I code/check16.py
# Computes r_{d,2}(n)-r_{d,3}(n) for d=2,3,4,5 in two readings and compares with the table of
# Conjecture 16 of Ballantine-Beck-Merca-Sagan (arXiv:2409.11268).
#  set   : r_{d,k}(n) = number of distinct d-regular partitions in pre_k(P_k(n))   (definition in the paper)
#  multi : number of lambda in P_k(n) with pre_k(lambda) d-regular                    (images counted with multiplicity)
import itertools, math
def parts(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0:
        yield (); return
    for a in range(min(n, maxp), 0, -1):
        for r in parts(n - a, a):
            yield (a,) + r
def pre(lam, k):
    return tuple(sorted((math.prod(c) for c in itertools.combinations(lam, k)), reverse=True))
def reg(mu, d): return all(x % d for x in mu)
def r(d, k, n, mode):
    imgs = [pre(l, k) for l in parts(n) if len(l) >= k]
    imgs = [m for m in imgs if reg(m, d)]
    return len(set(imgs)) if mode == 'set' else len(imgs)
def table(n, d):
    f = lambda m: n // m
    if d == 2: return (n + 2) // 4 if n % 2 == 0 else 0
    if d == 3: return [2*f(6), f(6), f(6)+1, 2*f(6)+1, f(6)+1, f(6)+1][n % 6]
    if d == 4: return [f(4), f(4), f(4)+1, f(4)+1][n % 4]
    if d == 5: return [3*f(10), 4*f(10), 3*f(10), 3*f(10)+1, 3*f(10)+1, 3*f(10)+2, 4*f(10)+2, 3*f(10)+2, 3*f(10)+2, 3*f(10)+3][n % 10]
N = 32
for d in (2, 3, 4, 5):
    for mode in ('set', 'multi'):
        bad = [(n, r(d, 2, n, mode) - r(d, 3, n, mode), table(n, d)) for n in range(1, N + 1)
               if r(d, 2, n, mode) - r(d, 3, n, mode) != table(n, d)]
        print(f"d={d} {mode:5s}: {len(bad)} mismatches for 1<=n<={N}; first: {bad[:3]}")
# explicit collisions used in the paper
for a, b in [((25, 3, 3), (15, 15, 1)), ((10, 2, 2), (8, 5, 1)), ((10, 3, 3), (9, 5, 2))]:
    print(a, b, sum(a), sum(b), pre(a, 3), pre(b, 3))
