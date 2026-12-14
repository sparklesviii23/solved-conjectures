"""Run with Python 3.9 or later."""
from math import comb


def coefficients(limit):
    a, k = [1], [1]
    for n in range(1, limit + 1):
        a.append(sum((-1)**(n-j) * comb(n-1, j-1) * (comb(2*j, j)//(j+1))
                     for j in range(1, n+1)))
        k.append(a[n] - sum(k[i]*a[n-2-i] for i in range(n-1)))
    return k


def direct(n):
    # Append any unused value that makes neither a bond nor a decreasing triple.
    def visit(prefix, unused):
        if not unused:
            return 1
        total = 0
        for v in unused:
            if prefix and abs(prefix[-1]-v) == 1:
                continue
            if any(w > v and max(prefix[:i]) > w
                   for i, w in enumerate(prefix) if i):
                continue
            total += visit(prefix + [v], unused - {v})
        return total
    return visit([], set(range(1, n+1)))


if __name__ == '__main__':
    counts = coefficients(30)
    assert counts[:11] == [1, 1, 0, 0, 2, 6, 13, 30, 76, 198, 518]
    for n in range(12):
        value = direct(n)
        assert value == counts[n], (n, value, counts[n])
    print("Source through 10 and direct search through 11 agree.")
    print("Coefficients from 0 through 30:", *counts)
