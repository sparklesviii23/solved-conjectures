"""Finite checks for the row omission and Schur complement identities."""
from fractions import Fraction
from itertools import product, permutations


def det(rows):
    if not rows:
        return 1
    return sum((-1)**j * v * det([r[:j]+r[j+1:] for r in rows[1:]])
               for j, v in enumerate(rows[0]))


def steps(A, omitted=None):
    rows = list(A)
    labels = list(range(3))
    for k in range(3):
        slots = [j for j in range(k, 3) if labels[j] != omitted]
        if not slots:
            return
        j = max(slots, key=lambda x: abs(rows[x][k]))
        value = abs(rows[j][k])
        losers = [labels[h] for h in slots if h != j and abs(rows[h][k]) == value]
        yield labels[j], value, losers
        if not value:
            return
        rows[k], rows[j] = rows[j], rows[k]
        labels[k], labels[j] = labels[j], labels[k]
        for h in slots:
            if h == k or labels[h] == omitted:
                continue
            ratio = rows[h][k] / rows[k][k]
            rows[h] = tuple(x-ratio*y for x,y in zip(rows[h], rows[k]))


total = ties = singular = 0
for entries in product(map(Fraction, (-1, 1)), repeat=9):
    A = [entries[i:i+3] for i in range(0, 9, 3)]
    run = list(steps(A))
    singular += not det(A)
    for k, (winner, value, losers) in enumerate(run):
        chosen = [s[0] for s in run[:k]]
        for order in permutations(chosen):
            base = [A[i][:k] for i in order]
            for i in [winner]+losers:
                aug = [A[j][:k+1] for j in (*order, i)]
                assert abs(det(aug)/det(base)) == value
        for i in losers:
            aux = list(steps(A, i))
            assert [x[:2] for x in aux[:k+1]] == [x[:2] for x in run[:k+1]]
            ties += 1
    total += 1
assert total == 512 and ties and singular
print(total, "sign matrices,", singular, "singular,", ties, "lost ties checked")
