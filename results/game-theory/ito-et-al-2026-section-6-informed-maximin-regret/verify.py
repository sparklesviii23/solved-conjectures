"""Small exact minimax and information recursion tests."""

from fractions import Fraction as Q
from itertools import product


def knots(lines):
    vals = {Q(0), Q(1)}
    for x, y in lines:
        for u, v in lines:
            if x - y != u - v:
                t = (v - y) / (x - y - u + v)
                if 0 <= t <= 1:
                    vals.add(t)
    return vals


def line(t, pair):
    a, b = pair
    return t * a + (1 - t) * b


def one_step(a, b, t):
    # Rows are the learner's actions. Each column pair indexes the choice of column in each model.
    def regrets(u):
        value = max(map(min, u))
        return [[value - v for v in row] for row in u]

    ra, rb = regrets(a), regrets(b)
    rows = [
        tuple(t * ra[x][i] + (1 - t) * rb[x][j] for x in range(2))
        for i, j in product(range(2), repeat=2)
    ]
    learner = min(max(line(h, p) for p in rows) for h in knots(rows))
    # A vertex of the maximizing split polytope has at least one pure column choice.
    split = []
    for i, j in [(0, 1), (0, 2), (1, 3), (2, 3)]:
        lines = list(zip(rows[i], rows[j]))
        split.extend(min(line(h, p) for p in lines) for h in knots(lines))
    assert max(split) == learner


sets = [list(zip(x[:2], x[2:])) for x in product((-1, 1), repeat=4)]
count = 0
for a, b in product(sets, repeat=2):
    for t in range(5):
        one_step(a, b, Q(t, 4))
        count += 1
print(count, "two-table games with exact primal and split values")


def evaluate(law):
    return min(sum(w * (max(p) - p[x]) for w, p in law) for x in range(2))


arms = [(Q(i, 3), Q(j, 3)) for i, j in product(range(4), repeat=2)]
count = 0
for a, b in product(arms, repeat=2):
    for t in range(5):
        law = [(Q(t, 4), a), (1 - Q(t, 4), b)]
        brute = min(
            sum(
                w * (2 * max(p) - p[x] - p[x] * p[i] - (1 - p[x]) * p[j])
                for w, p in law
            )
            for x, i, j in product(range(2), repeat=3)
        )
        rec = min(
            sum(w * (max(p) - p[x]) for w, p in law)
            + evaluate([(w * p[x], p) for w, p in law])
            + evaluate([(w * (1 - p[x]), p) for w, p in law])
            for x in range(2)
        )
        assert 2 * brute == 2 * rec
        count += 1
print(count, "two-round one-column recursions compared with all deterministic plans")
