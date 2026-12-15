"""Independent small-graph checks for the two layer recurrences."""

from fractions import Fraction
from itertools import combinations
from math import comb


def capacity(n, m, k):
    # Store one example maximizing the objective at each state.
    states = [{} for _ in range(n + 1)]
    states[1][0, 1, 0] = (0, (1,))
    for t in range(1, n):
        for (a, b, q), (value, layers) in states[t].items():
            for c in range(1, n - t + 1):
                if b * c < k or a + b + c < k + 1:
                    continue
                new = min(m, q + b * c + comb(c, 2))
                key = (b, c, new)
                candidate = (value + n - t, layers + (c,))
                states[t + c][key] = max(states[t + c].get(key, (-1, ())), candidate)
    return max(
        (val for (a, b, q), val in states[n].items() if a + b >= k + 1 and q == m),
        default=None,
    )


def possible(b, left, x, right, k):
    degree = 2 * x + left + right
    if k % 2 and b == 2 and left and right and degree == 2 * k:
        return False
    return degree >= k * b


def exact(n, k):
    states = [{} for _ in range(n + 1)]
    states[1][1, 0, 0] = 0
    answer = {}
    for t in range(1, n + 1):
        for (b, left, q), value in states[t].items():
            for x in range(comb(b, 2) + 1):
                if t == n and possible(b, left, x, 0, k):
                    answer[q + x] = max(answer.get(q + x, -1), value)
                for c in range(1, n - t + 1):
                    for right in range(k, b * c + 1):
                        if possible(b, left, x, right, k):
                            key = (c, right, q + x + right)
                            st = states[t + c]
                            st[key] = max(st.get(key, -1), value + n - t)
    return answer


def graphs(n, minimum):
    """Enumerate complements with a degree cap, so that no valid graph is lost."""
    edges = list(combinations(range(n), 2))
    nbr = [(1 << n) - 1 - (1 << i) for i in range(n)]

    def rec(start, m):
        yield m, nbr
        for e in range(start, len(edges)):
            i, j = edges[e]
            if nbr[i].bit_count() > minimum and nbr[j].bit_count() > minimum:
                nbr[i] ^= 1 << j
                nbr[j] ^= 1 << i
                yield from rec(e + 1, m - 1)
                nbr[i] ^= 1 << j
                nbr[j] ^= 1 << i

    yield from rec(0, len(edges))


def brute(n, minimum):
    cuts = [(s, [i for i in range(n) if (s >> i) & 1]) for s in range(1, 1 << (n - 1))]
    actual = {k: {} for k in range(minimum, n)}
    count = 0
    for m, nbr in graphs(n, minimum):
        count += 1
        conn = min(sum((nbr[i] & ~s).bit_count() for i in shore) for s, shore in cuts)
        if conn < minimum:
            continue
        best = 0
        for root in range(n):
            seen = layer = 1 << root
            value = 0
            while seen.bit_count() < n:
                value += n - seen.bit_count()
                adj = 0
                for i in range(n):
                    if (layer >> i) & 1:
                        adj |= nbr[i]
                layer = adj & ~seen
                assert layer
                seen |= layer
            best = max(best, value)
        for k in range(minimum, conn + 1):
            actual[k][m] = max(actual[k].get(m, -1), best)
    return actual, count


def main():
    total = checks = 0
    for n in range(3, 8):
        minimum = 2 if n < 7 else 4
        actual, count = brute(n, minimum)
        total += count
        for k, table in actual.items():
            assert exact(n, k) == table
            for m in range(comb(n, 2) + 1):
                checks += 1
                best = max(v for edges, v in table.items() if edges >= m)
                assert capacity(n, m, k)[0] == best
        print("order", n, "minimum degree at least", minimum, "graphs", count)
    assert not possible(2, 5, 0, 5, 5)
    assert possible(2, 5, 1, 5, 5)
    print("graphs checked:", total)
    print("threshold maxima compared:", checks)
    print("all exact edge counts matched")
    for n, m, k in [(24, 80, 5), (25, 119, 4), (30, 200, 8)]:
        value, layers = capacity(n, m, k)
        print((n, m, k), "rho", Fraction(value, n - 1), "layers", layers)


if __name__ == "__main__":
    main()
