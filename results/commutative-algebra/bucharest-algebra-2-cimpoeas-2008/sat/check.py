# check.py n k d file : independent check that the intervals in file, plus singletons for the
# uncovered elements, form a partition of P = {a in [0,k]^n : |a| >= k} with all tops rho >= d.
# Prints VALID or INVALID with a reason.  rho(e) = #{i : e_i = k}.
import sys, itertools
n, k, d = map(int, sys.argv[1:4])
ints = [tuple(tuple(int(ch) for ch in s) for s in l.split()) for l in open(sys.argv[4]) if l.strip()]
seen = set()
def bad(msg): print("INVALID", msg); sys.exit(1)
for c, e in ints:
    if len(c) != n or len(e) != n: bad("length")
    if any(c[i] > e[i] or e[i] > k for i in range(n)): bad(("order", c, e))
    if sum(c) < k: bad(("bottom not in m^k", c))
    if sum(1 for x in e if x == k) < d: bad(("top rho", e))
    for a in itertools.product(*[range(c[i], e[i] + 1) for i in range(n)]):
        if a in seen: bad(("overlap", a))
        seen.add(a)
cnt = 0
for a in itertools.product(range(k + 1), repeat=n):
    if sum(a) >= k:
        cnt += 1
        if a not in seen and sum(1 for x in a if x == k) < d: bad(("uncovered", a))
print(f"VALID n={n} k={k} d={d} intervals={len(ints)} |P|={cnt} covered={len(seen)}")
