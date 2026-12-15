"""Exact finite answer. Use python3 verify.py N k or run without arguments for checks."""

from math import isqrt
from sys import argv


def ap_length(n, mask):
    best = 1
    for d in range(1, n):
        if best * d >= n:
            break
        starts = mask
        length = 0
        while starts:
            length += 1
            starts &= starts >> d
        best = max(best, length)
    return best


def colors(n, mask, parity):
    positions = [i for i in range(parity, n, 2) if not (mask >> i & 1)]
    m = len(positions)
    if m == 0:
        return 0
    closed = []
    for i, x in enumerate(positions):
        closed.append(
            (1 << i)
            | sum(1 << j for j, y in enumerate(positions) if mask >> ((x + y) // 2) & 1)
        )
    independent = [1]
    for t in range(1, 1 << m):
        bit = t & -t
        x = bit.bit_length() - 1
        independent.append(independent[t ^ bit] + independent[t & ~closed[x]])
    for q in range(1, m + 1):
        if (
            sum(
                (-1) ** (m - t.bit_count()) * count**q
                for t, count in enumerate(independent)
            )
            > 0
        ):
            return q
    raise AssertionError


def row(n):
    h = (n + 9) // 10
    ans = [None] + [n] * (n - h)
    for mask in range(1, 1 << n):
        size = mask.bit_count()
        if h <= size < n:
            q = max(colors(n, mask, 0), colors(n, mask, 1))
            length = ap_length(n, mask)
            for k in range(q, n - size + 1):
                ans[k] = min(ans[k], length)
    return ans


def one(n):
    h = (n + 9) // 10
    best = 1 if h == 1 else max(2, (h + 1) // 2)
    for p in range(3, n, 2):
        if p - 1 >= best:
            break
        if all(p % j for j in range(3, isqrt(p) + 1, 2)):
            best = min(best, max(p - 1, (n + p - 2) // p))
    return best


def partitions(n):
    # Enumerate color names in order of first use. Zero is uncolored.
    answer = [None] + [n] * (n - (n + 9) // 10)

    def visit(word, k):
        if len(word) < n:
            for c in range(k + 2):
                visit(word + [c], max(k, c))
            return
        r = [x for x in range(n) if word[x] == 0]
        if not k or 10 * len(r) < n:
            return
        longest = 1
        for x in r:
            for d in range(1, min(x + 1, n - x)):
                if word[x - d] and word[x - d] == word[x + d]:
                    return
            for y in r:
                if x < y:
                    t = 2
                    while x + t * (y - x) in r:
                        t += 1
                    longest = max(longest, t)
        answer[k] = min(answer[k], longest)

    visit([], 0)
    return answer


def check():
    comparisons = 0
    for n in range(2, 10):
        r = row(n)
        assert r == partitions(n)
        assert r[1] == one(n)
        comparisons += len(r) - 1
    print(f"Parity formula vs direct partitions: {comparisons} admissible input pairs.")
    # Check longer one-color inputs by enumerating every possible closed class
    # (up to enlargement when the step is at least three).
    for n in range(2, 70):
        h = (n + 9) // 10
        ans = n
        for d in range(1, n, 2):
            for start in range(h + 1 if d == 1 else d):
                size = n - h if d == 1 else len(range(start, n, d))
                mask = (
                    (1 << n)
                    - 1
                    - sum(1 << x for x in range(start, start + d * size, d))
                )
                if mask.bit_count() >= h:
                    ans = min(ans, ap_length(n, mask))
        assert one(n) == ans
    print("One-color formula checked for 2 <= N <= 69.")
    print(
        "One-color values at 100, 1000, 10000:", *(one(n) for n in (100, 1000, 10000))
    )


if __name__ == "__main__":
    if len(argv) == 1:
        check()
    else:
        n, k = map(int, argv[1:])
        if not 1 <= k <= n - (n + 9) // 10:
            raise SystemExit("Require 1 <= k <= N - ceil(N/10).")
        print(one(n) if k == 1 else row(n)[k])
