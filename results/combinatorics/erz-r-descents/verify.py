"""Check the two r-descent formulas using exact integer arithmetic."""

from collections import Counter
from itertools import combinations, permutations


def distributions(n, r, forbidden):
    counts = Counter()
    for p in permutations(range(n)):
        triples = combinations(p, 3)
        if any(tuple(sorted(q).index(a) + 1 for a in q) in forbidden
               for q in triples):
            continue
        counts[sum(a - b > r for a, b in zip(p, p[1:]))] += 1
    return counts


def block_series(n, r, first):
    # Suffix / transfer recurrence expanded by actual block sizes.
    # In the second class all lengths in state r+1 share one weight.
    states = [Counter() for _ in range(n + 1)]
    states[0][(0, 0)] = 1
    for used in range(n):
        for (prev, drops), c in states[used].items():
            for length in range(1, n - used + 1):
                tag = length if first else min(r + 1, length)
                drop = prev and (
                    prev + (length > 1) > r if first else prev + tag >= r + 2)
                states[used + length][tag, drops + bool(drop)] += c
    counts = Counter()
    for (_, drops), c in states[n].items():
        counts[drops] += c
    return counts


def rational_series(n, r):
    # Multiply the power series by the stated denominator and solve
    # coefficient by coefficient; expand u=t-1 as a signed pair.
    assert r >= 2
    rows = []
    for m in range(n + 1):
        row = Counter()
        for d, c in ((0, 1), (1, -1)):
            if m == d:
                row[0] += c
        if m == r:
            row[0] += 1
            row[1] -= 1
        if m:
            for k, c in rows[m - 1].items():
                row[k] += 2 * c
        for d, sign in ((r, 1), (r + 1, -1), (r + 2, 1)):
            if m >= d:
                for k, c in rows[m - d].items():
                    row[k + 1] += sign * c
                    row[k] -= sign * c
        assert min(row.values(), default=0) >= 0
        rows.append(+row)
    return rows[n]


def main():
    pairs = ({(1, 2, 3), (1, 3, 2)}, {(1, 3, 2), (2, 1, 3)})
    checked = 0
    for n in range(9):
        for r in range(1, max(2, n + 1)):
            a, b = [distributions(n, r, pair) for pair in pairs]
            assert a == block_series(n, r, True), (n, r, "first class")
            assert b == block_series(n, r, False), (n, r, "second class")
            if r >= 2:
                assert a == rational_series(n, r), (n, r, "rational formula")
            if r == 1:
                assert a == b, (n, "big-descents equivalence")
            checked += 2
    assert rational_series(4, 2) == Counter({0: 6, 1: 2})
    assert block_series(4, 2, False) == Counter({0: 5, 1: 3})
    print(f"{checked} class/length/threshold checks passed (length 0–8).")
    print("Length 4, threshold 2: 6 + 2t versus 5 + 3t.")


if __name__ == "__main__":
    main()
