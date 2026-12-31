"""A direct lower-bound certificate for the first 77 positive squares."""
import subprocess
import sys
from itertools import combinations, combinations_with_replacement

roots = (
    2, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 22, 31, 41, 42, 43, 45, 47,
    48, 52, 53, 55, 60, 61, 62, 65, 66, 68, 69, 70, 72, 74, 75, 76, 77,
)


def check(values):
    if len(set(values)) != 35 or len(values) != 35 or not set(values) <= set(range(1, 78)):
        raise ValueError("Expected 35 distinct roots from 1 to 77")
    seen = {}
    for a, b in combinations_with_replacement(values, 2):
        s = a*a + b*b
        if s in seen:
            raise ValueError(f"Equal sum {s} for {seen[s]} and {(a, b)}")
        seen[s] = a, b
    print(f"{len(values)} roots, {len(seen)} distinct sums including the diagonal")


def collision_counts(n):
    # Derive the forbidden sets directly by equal positive differences.
    reps = {}
    forbidden = set()
    for a, b in combinations(range(1, n+1), 2):
        d = b*b - a*a
        for c, e in reps.setdefault(d, []):
            forbidden.add(frozenset((a, b, c, e)))
        reps[d].append((a, b))
    return tuple(sum(len(s) == k for s in forbidden) for k in (3, 4))


def parity_search(program):
    # The outer counts and the six negative decisions are reproducibility checks.
    counts = [(69, 0), (7660, 11), (300421, 352), (161636, 114), (3104, 0), (18, 0)]
    rows = subprocess.check_output([program, '77', '36', 'diag'], text=True).splitlines()
    if [int(s.split()[-1]) for s in rows[:2]] != [20, 21]:
        raise ValueError("Unexpected one-parity maxima")
    expected = []
    for odd, (visited, compatible) in enumerate(counts, 15):
        side = 'odd' if odd >= 18 else 'even'
        expected.append(f'odd={odd} even={36-odd} outer={side} visited={visited} cross-only={compatible} NO')
    if rows[2:] != expected + ['n=77 k=36 NO']:
        raise ValueError(rows)
    print(*rows, sep='\n')
    rows = subprocess.check_output([program, '77', '35'], text=True).splitlines()
    if rows[-1] != 'n=77 k=35 YES':
        raise ValueError(rows)
    witness = next(row for row in rows if row.startswith('Witness'))
    values = tuple(map(int, witness.split(':')[1].split()))
    if values != roots:
        raise ValueError("Search and supplied witnesses differ")
    print(witness)
    print(rows[-1])


if __name__ == "__main__":
    check(roots)
    if collision_counts(77) != (25, 905):
        raise ValueError("Unexpected conflict counts")
    print("Equal positive differences give 25 forbidden triples and 905 quadruples.")
    if len(sys.argv) > 1:
        parity_search(sys.argv[1])
