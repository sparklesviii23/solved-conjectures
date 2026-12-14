"""Finite coordinate checks in the sup metric."""
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")


def dist(x, y):
    return max(abs(a-b) for a, b in zip(x, y))


count = 0
for m in range(1, 4):
    R, L = 2, 8
    for a in product((-1, 0, 1), repeat=m):
        p = tuple(-L-t for t in a)+(0,)
        q = [tuple(L if i == j else 0 for i in range(m+1)) for j in range(m)]
        for i in range(m):
            assert dist(p, q[i]) == 2*L+a[i]
        for x in product(range(-R, R+1), repeat=m+1):
            lower = max(dist(p, y)-dist(y, x) for y in q)
            upper = dist(x, p)
            assert lower == upper == L+max(x[i]+a[i] for i in range(m))
            count += 1
print(count, "distance identities with one additional unrestricted coordinate passed.")
