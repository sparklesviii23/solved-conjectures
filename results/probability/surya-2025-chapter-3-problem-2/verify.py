"""Exact finite checks of the conditional moment and capacity arguments."""

from collections import Counter
from itertools import combinations, permutations
from math import comb, perm

n, N = 4, 5
edges = list(combinations(range(N), 2))
idx = {e: i for i, e in enumerate(edges)}
rows = list(combinations(range(n), 2))


def induced(bits, vertices, positions):
    return sum(
        ((bits >> positions[tuple(sorted(pair))]) & 1) << i
        for i, pair in enumerate(combinations(vertices, 2))
    )


def check(k):
    # At p_2=2/3 the mass of H is 2^e(H) / 3^B_N.
    sets = list(combinations(range(n), k))
    B = comb(k, 2)
    D = 3 ** len(edges)
    samples = [
        (
            2 ** h.bit_count(),
            Counter(induced(h, f, idx) for f in permutations(range(N), k)),
        )
        for h in range(1 << len(edges))
    ]
    rpos = {e: i for i, e in enumerate(rows)}
    allA = [a for j in range(1, k + 1) for a in combinations(range(n), j)]
    for g in range(1 << len(rows)):
        patterns = [(s, induced(g, s, rpos)) for s in sets]
        choices = Counter()
        Y1 = Y2 = 0
        # The random variable Y in the proof with equal sampling weights,
        # multiplied by |sets| (N)_k 2^B.
        scale = len(sets) * perm(N, k) * 2**B
        for weight, cnt in samples:
            y = sum(cnt[a] * 3**B * 2 ** (B - a.bit_count()) for s, a in patterns)
            Y1 += weight * y
            Y2 += weight * y * y
            if y:
                choices[next(s for s, a in patterns if cnt[a])] += weight
        assert Y1 == D * scale
        for a in allA:
            j = len(a)
            mass = sum(w for s, w in choices.items() if set(a) <= set(s))
            assert (
                mass * 3 ** comb(j, 2)
                <= D * N**j * 2 ** induced(g, a, rpos).bit_count()
            )

        # Independently enumerate overlaps of two injections. On the common
        # vertices a partial isomorphism specifies all the repeated images.
        total = 0
        for s in sets:
            for t in sets:
                for j in range(k + 1):
                    ways = perm(N - k, k - j)
                    if not ways:
                        continue
                    for a in combinations(s, j):
                        sub = induced(g, a, rpos)
                        maps = sum(
                            induced(g, b, rpos) == sub for b in permutations(t, j)
                        )
                        total += (
                            ways * maps * 3 ** comb(j, 2) * 2 ** (B - sub.bit_count())
                        )
        assert Y2 * len(sets) ** 2 * perm(N, k) * 2**B == D * scale**2 * total
    print(
        f"k={k}: all 64 x 1024 graph pairs passed. Both moments and the choice constraints agree."
    )


if __name__ == "__main__":
    for k in (2, 3, 4):
        check(k)
    print("Exact finite examples at p2 = 2/3. The asymptotic proofs are in paper.tex.")
