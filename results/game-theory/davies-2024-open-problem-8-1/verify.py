"""Use unreduced forms and compare both ways. No canonicalization."""

from functools import cache
from itertools import combinations


def right(*xs):
    return frozenset(xs)


@cache
def ge(x, y):
    if not x or not y:
        return x == y
    return all(any(ge(a, b) for b in y) for a in x)


def eq(x, y):
    return ge(x, y) and ge(y, x)


@cache
def add(x, y):
    return right(*(add(a, y) for a in x), *(add(x, b) for b in y))


@cache
def runs(g):
    if not g:
        return {0}
    return {1 + t for h in g for t in runs(h)}


def bounds(g):
    return min(runs(g)), max(runs(g))


def good(g, h):
    return h in g and all(not ge(h, x) or ge(x, h) for x in g)


zero = right()
I = right(zero)
J = right(I)
B = right(zero, I, J)
C = right(B, add(J, B))
D = right(B, add(I, B))
A = right(D, add(J, D), C, add(I, C))
assert [bounds(x) for x in (B, C, D, A)] == [(1, 3), (2, 6), (2, 5), (3, 8)]
assert eq(add(A, B), add(C, D))
assert bounds(add(A, B)) == (4, 11)
assert good(C, B) and good(D, B) and good(A, C) and good(A, D)

# A split of C or D must leave B after one move, hence be B+K.
# Generate all forms of birthday <=3 to cover every possible K.
forms = {zero}
for _ in range(3):
    forms = {
        frozenset(s) for j in range(len(forms) + 1) for s in combinations(forms, j)
    }
assert len(forms) == 16
for target in (C, D):
    assert not any(eq(target, add(B, k)) for k in forms)
# Both distinct good atomic options would have to be summands of A.
assert not eq(C, D) and not eq(A, add(C, D))
print(
    "A+B and C+D compare both ways. Their shortest and longest runs have lengths 4 and 11."
)
print(
    "Good options confirmed. All 16 possible forms through day 3 tested for each residual factor."
)
print("C and D are distinct. Their sum differs from A.")
