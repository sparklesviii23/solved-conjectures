"""Exact checks for the weighted trace calculation and the square torus."""

from itertools import product

# (a*x + b*y)^2 - 2*a*b*x*y = (a*x)^2 + (b*y)^2.
# Keys are sorted tuples of formal indeterminates, with integer coefficients.
terms = [("a", "x"), ("b", "y")]
square = {}
for r, s in product(terms, repeat=2):
    key = tuple(sorted(r + s))
    square[key] = square.get(key, 0) + 1
assert square.pop(("a", "b", "x", "y")) == 2
assert square == {("a", "a", "x", "x"): 1, ("b", "b", "y", "y"): 1}
print("Weighted trace identity verified in the integer polynomial ring.")

frequencies = {(a, b) for a, b in product(range(-2, 3), repeat=2) if a * a + b * b == 5}
signs = {(1, 2): 1, (1, -2): -1, (2, 1): -1, (2, -1): 1}
assert len(frequencies) == 8
assert frequencies == set(signs) | {(-a, -b) for a, b in signs}
assert sum(signs.values()) == 0
tensor = [
    [sum(s * v[i] * v[j] for v, s in signs.items()) for j in range(2)] for i in range(2)
]
assert tensor == [[0, 0], [0, 0]]
print("Square torus multiplicity:", len(frequencies))
print("Signed sum of pair constants:", sum(signs.values()))
print("Signed sum of frequency tensors:", tensor)
