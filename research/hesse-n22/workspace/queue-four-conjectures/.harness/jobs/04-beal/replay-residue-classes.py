"""Uncached independent replay in both full cubic residue rings."""
import json
from itertools import product
from pathlib import Path


def projected_points(m):
    points = [set() for _ in range(5)]
    for a, b, c in product(range(m), repeat=3):
        # Square twice using coefficients specific to α³=2, then multiply by g.
        u, v, w = a, b, c
        for _ in range(2):
            u, v, w = u*u+4*v*w, 2*u*v+2*w*w, v*v+2*u*w
        u, v, w = (a*u+2*(b*w+c*v)) % m, (a*v+b*u+2*c*w) % m, (a*w+b*v+c*u) % m
        for ideals in points:
            ideals.add((v, w, u))
            u, v, w = (2*w-u) % m, (u-v) % m, (v-w) % m
    return points


rows = json.loads(Path(__file__).with_name("residue-classes.json").read_text())
assert [(row["h"], row["i"]) for row in rows] == [
    (h, i) for h in range(1, 15) if h % 3 for i in range(5)]
for modulus in (25, 31):
    points = projected_points(modulus)
    for row in rows:
        k, r = divmod(row["h"], 3)
        target = [0, 0]
        target[r-1] = (-2**k) % modulus
        actual = [a for a in range(modulus) if (*target, a) in points[row["i"]]]
        assert actual == row[f"mod{modulus}"], (row, modulus, actual)
    print(f"All 50 scalar projections agree modulo {modulus}; {modulus**3} coefficient triples checked.")
