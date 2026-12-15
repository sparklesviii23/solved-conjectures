"""Check the simply laced root obstruction with integer arithmetic."""

from itertools import combinations, product


def det(a):
    if not a:
        return 1
    return sum(
        (-1) ** j * x * det([row[:j] + row[j + 1 :] for row in a[1:]])
        for j, x in enumerate(a[0])
        if x
    )


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def apply(matrix, x):
    return tuple(dot(row, x) for row in matrix)


def clique(roots, dual):
    """Largest family with all off-diagonal inner products one."""
    adj = [sum(1 << j for j, v in enumerate(dual) if dot(u, v) == 1) for u in roots]
    best = 0

    def visit(available, k):
        nonlocal best
        best = max(best, k)
        while k + bin(available).count("1") > best:
            low = available & -available
            available ^= low
            visit(available & adj[low.bit_length() - 1], k + 1)

    visit((1 << len(roots)) - 1, 0)
    return best


def exceptional():
    c = [[2 * int(i == j) for j in range(6)] for i in range(6)]
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)]:
        c[i][j] = c[j][i] = -1
    g = [[1 + int(i == j) for i in range(6)] for j in range(6)]
    assert det(c) == 3 and det(g) == 7
    roots = {tuple(int(i == j) for i in range(6)) for j in range(6)}
    queue = list(roots)
    while queue:
        x = queue.pop()
        assert dot(x, apply(c, x)) == 2
        for i, k in enumerate(apply(c, x)):
            y = list(x)
            y[i] -= k
            y = tuple(y)
            if y not in roots:
                roots.add(y)
                queue.append(y)
    assert len(roots) == 72
    roots = sorted(roots)
    best = clique(roots, [apply(c, x) for x in roots])
    assert best == 5
    print("E6 determinants", det(c), det(g), "roots", len(roots), "maximum", best)


def classical(m):
    roots = []
    for i, j in combinations(range(m), 2):
        for a, b in product((-1, 1), repeat=2):
            x = [0] * m
            x[i], x[j] = a, b
            roots.append(tuple(x))
    assert len(roots) == 2 * m * (m - 1)
    best = clique(roots, roots)
    assert best == m - 1
    print("D" + str(m), "roots", len(roots), "maximum", best)


exceptional()
for m in range(4, 11):
    classical(m)
