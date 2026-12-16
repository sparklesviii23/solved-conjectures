# Replay: python3 -I code/check17.py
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
def r(d, k, n):
    return len({pre(l, k) for l in parts(n) if len(l) >= k} & {m for m in {pre(l, k) for l in parts(n) if len(l) >= k} if all(x % d for x in m)})
bad = 0
for p in (2, 3, 5, 7, 11):
    for n in range(1, 41):
        v = r(p, 1, n) - r(p, 2, n)
        if v != (0 if n % p == 0 else 1):
            bad += 1; print("FAIL", p, n, v)
print("checked p in {2,3,5,7,11}, 1<=n<=40; failures:", bad)
