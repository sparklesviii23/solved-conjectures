"""Integer certificates for a five-dimensional norm. No dependencies."""

from itertools import combinations, product

Q = (
    (2, 1, 1, 10, 1),
    (-1, -2, -1, 11, 1),
    (1, -2, 0, 4, 1),
    (1, -1, -1, 5, 1),
    (0, -2, 1, 3, -1),
    (2, -1, 1, 6, -1),
    (-1, 0, 1, 8, -1),
    (0, -1, 2, 9, -1),
)
d = tuple(q[3] + 1 for q in Q)
R = tuple(tuple(s * x for x in q) + (-b,) for s in (1, -1) for q, b in zip(Q, d))
P = (0, 1, 2, 3, 12, 13, 14, 15)
M = tuple(k ^ 8 for k in P)
Z = ((1, 1, 0, 0, 400), (1, -1, 0, 0, 400), (1, 0, 0, 0, 400))


def dot(x, y):
    assert len(x) == len(y)
    return sum(a * b for a, b in zip(x, y))


def det(A):
    a = [list(r) for r in A]
    n = len(a)
    sign = last = 1
    for i in range(n - 1):
        p = next((k for k in range(i, n) if a[k][i]), None)
        if p is None:
            return 0
        if p != i:
            sign = -sign
            a[i], a[p] = a[p], a[i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                num = a[i][i] * a[j][k] - a[i][k] * a[j][i]
                a[j][k], rem = divmod(num, last)
                assert rem == 0
        last = a[i][i]
    return sign * a[-1][-1]


def slack(I, H):
    A = [R[i] for i in I]
    D = det(A)
    if not D:
        return None
    y = [det([r[:k] + (-H[i],) + r[k + 1 :] for i, r in zip(I, A)]) for k in range(6)]
    vals = [(dot(r, y) + h * D) * (-1 if D > 0 else 1) for r, h in zip(R, H)]
    assert all(vals[i] == 0 for i in I)
    return abs(D), min(v for i, v in enumerate(vals) if i not in I)


assert det(Q[:5]) == -147
assert det([q[:4] for q in Q[:4]]) == 99
assert det([q[:4] for q in Q[4:]]) == -24
H = []
for z in Z:
    u = [dot(r[:5], z) for r in R]
    assert all(u[i] > 0 and u[j] < 0 for i, j in zip(P, M))
    h = tuple(map(abs, u))
    assert all(h[4] * d[i] > h[i] * d[4] for i in range(8) if i != 4)
    H.append(h)
bases = [
    ("1236", "78", 384, (202104, 206808, 204456)),
    ("1345", "56", 672, (92496, 83376, 87936)),
    ("135", "578", 312, (39216, 34704, 36960)),
    ("15", "2346", 798, (302904, 297864, 300384)),
    ("24", "3567", 90, (144720, 144960, 144840)),
    ("1234", "68", 108, (-144, -72, 72)),
]
certs = [
    ("24", (0, -26, 0, 0, 17, 0, 21, 7, 0, 0, 0, -41, 0, 23, 0, 7), (3324, 2996, 3160)),
    ("78", (0, 0, 13, 9, 5, 0, 0, -13, 0, 13, 0, 0, 0, 6, -23, 0), (3916, 4032, 3974)),
    ("48", (5, 4, 0, -9, 7, 2, 1, -10) + (0,) * 8, (6, -18, -6)),
    ("48", (2, 3, 7, -12, 0, 5, 6, -11) + (0,) * 8, (-20, 4, -8)),
]
pairs = set(product(range(1, 9), repeat=2))
patterns = []
for k, h in enumerate(H):
    yes = set()
    no = {(i, i) for i in range(1, 9) if i != 5}
    for A, B, D, m in bases:
        a, b = list(map(int, A)), list(map(int, B))
        I = sorted([P[i - 1] for i in a] + [M[j - 1] for j in b])
        assert slack(I, h) == (D, m[k])
        if m[k] > 0:
            yes.update(product(a, b))
            yes.update(product(b, a))
    for label, w, target in certs:
        i, j = map(int, label)
        assert {r for r, x in enumerate(w) if x < 0} == {P[i - 1], M[j - 1]}
        assert all(dot(w, c) == 0 for c in zip(*R))
        assert dot(w, h) == target[k]
        if target[k] > 0:
            no.update([(i, j), (j, i)])
    assert not yes & no and yes | no == pairs
    patterns.append(yes)
    print("direction", Z[k], "present", len(yes), "excluded", 256 - len(yes))
assert patterns[0] == patterns[1] and patterns[2] == patterns[0] | {(4, 8), (8, 4)}
assert len(patterns[2]) == 53 and len(patterns[0]) == 51

# Independent enumeration of all nonsingular sets of six active inequalities.
counts = [0] * 3
found = [set() for _ in Z]
for I in combinations(range(16), 6):
    for k, h in enumerate(H):
        result = slack(I, h)
        if result is None:
            break
        if result[1] < 0:
            continue
        assert result[1] > 0
        counts[k] += 1
        found[k].update((i, j) for i, j in pairs if P[i - 1] in I and M[j - 1] in I)
assert patterns == found
print("All 8008 row subsets tested. Feasible bases:", counts)
