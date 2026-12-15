"""Check the rotation data, the full modular induction step and finite orbits."""

A = ((5, 0, 0), (0, 3, -4), (0, 4, 3))
B = ((3, 0, 4), (0, 5, 0), (-4, 0, 3))
v = (0, 0, 1)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def apply(matrix, x):
    return tuple(dot(row, x) for row in matrix)


def mod(x, c=1):
    return tuple((c * a) % 5 for a in x)


for matrix in (A, B):
    for i, r in enumerate(matrix):
        for j, s in enumerate(matrix):
            assert dot(r, s) == 25 * (i == j)
    a, b, c = matrix
    assert (
        sum(
            a[i] * (b[(i + 1) % 3] * c[(i + 2) % 3] - b[(i + 2) % 3] * c[(i + 1) % 3])
            for i in range(3)
        )
        == 125
    )

a, b = apply(A, v), apply(B, v)
assert mod(apply(A, a)) == mod(a)
assert mod(apply(A, b)) == mod(a, 3)
assert mod(apply(B, a)) == mod(b, 3)
assert mod(apply(B, b)) == mod(b)
left = {mod(a, c) for c in range(1, 5)}
right = {mod(b, c) for c in range(1, 5)}
assert len(left | right) == 8
for z in left | right | {v}:
    assert mod(apply(A, z)) in left and mod(apply(B, z)) in right
print("Orthogonality, determinants, and all modular transitions passed")

points = {v}
for n in range(1, 17):
    points = {apply(matrix, x) for x in points for matrix in (A, B)}
    assert len(points) == 2**n
    assert all(dot(x, x) == 25**n for x in points)
    # After clearing denominators the small-ball diameter is 2/3.
    # Check r_n^2 < R_n^3 exactly as well.
    assert 25 ** (3 * n) < 8 * 9 * 125 ** (2 * n)
    if n in (1, 4, 8, 12, 16):
        print(n, "letters", len(points), "distinct integer vectors of norm", 5**n)
