"""Finite part of the proof. Only integers and exact rational numbers occur."""
from fractions import Fraction
from functools import lru_cache
from math import factorial


def odd_classes(n, low=1, z=1, parity=0):
    """List centralizer orders by increasing distinct cycle lengths."""
    if n == 0 and parity:
        yield z
    for j in range(low, n + 1):
        for m in range(1, n // j + 1):
            yield from odd_classes(n - m*j, j + 1, z*j**m*factorial(m),
                                   (parity + (j-1)*m) % 2)


@lru_cache(None)
def prob(i, m):
    if m == 0:
        return Fraction(1)
    if m < 0:
        return Fraction(0)
    return (prob(i, m-1)/2**i + (m-2)*prob(i, m-2))/m


@lru_cache(None)
def term(i, m):
    w = prob(i, m)
    k = w.denominator.bit_length() - 1
    assert w > 0 and 2**k == w.denominator
    return w.numerator, k


def table(n):
    """One weight for each dyadic grouping, including repeated weights."""
    W = [{}, {}]

    def add(i, t, p, a, e):
        if not t:
            W[p].setdefault(e, []).append(a)
            return
        for m in range(t % 2, t + 1, 2):
            b, k = term(i, m)
            add(i+1, (t-m)//2, (p + (m if i else 0)) % 2, a*b, e+k)

    add(0, n, 0, 1, 0)
    for row in W:
        E = max(row)
        assert min(row) >= 1
        assert sum(sum(A) << (E-e) for e, A in row.items()) == 1 << (E-1)
    return W


def merge(X):
    """Union of closed integer intervals. Remove empty intervals."""
    Y = []
    for l, r in sorted(X):
        if l > r:
            continue
        if Y and l <= Y[-1][1]+1:
            Y[-1] = (Y[-1][0], max(r, Y[-1][1]))
        else:
            Y.append((l, r))
    return Y


def keep(X, count):
    return sorted(X, key=lambda a: a[1]-a[0], reverse=True)[:count]


def covers(X, e, k):
    return e >= k and any(16*l <= 2**e <= 4*r for l, r in X)


def certify(W, k, limit, cap):
    """Produce inner bounds only. A successful return proves coverage."""
    X = [(0, 0)]
    E = max(W)
    for e in range(1, E+1):
        A = sorted(W.get(e, []))
        if sum(r-l+1 for l, r in X) < cap:
            X = [(2*j, 2*j) for l, r in X for j in range(l, r+1)]
        elif not A:
            # At a final gap, take attainable sums on the previous grid.
            if e < E-3:
                return None
            sums = [0]
            for f in range(e, E+1):
                for v in W.get(f, []):
                    sums += [x + (v << (E-f)) for x in sums]
            scale = 1 << (E-e+1)
            shifts = set(x//scale for x in sums if x % scale == 0)
            Y = merge([(l+x, r+x) for x in shifts for l, r in X if r-l > 1])
            return e-1 if covers(Y, e-1, k) else None
        else:
            v = A.pop(0)
            assert v % 2
            X = merge([(2*l+v-1, 2*r+1) for l, r in X])
            if not X:
                return None
        for v in A:
            X = merge(X + [(l+v, r+v) for l, r in X])
            if len(X) > 2500:
                X = keep(X, 1500)
        if max(r-l for l, r in X) > 60:
            X = keep(X, limit)
        if covers(X, e, k):
            return e
    return None


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    for n in range(2, 12):
        total = factorial(n)
        sizes = [total//z for z in odd_classes(n)]
        assert sum(sizes) == total//2
        sums = {0}
        for size in sizes:
            sums |= {s+size for s in sums if 4*(s+size) <= total}
        assert (total % 4 == 0 and total//4 in sums) == (n not in (2, 3, 6))
    print("All conjugacy classes, 2 through 11. Exceptions 2, 3, 6.")
    for n in range(12, 20, 2):
        W = table(n)[1]
        E = max(W)
        bits = 1
        for e, A in W.items():
            for v in A:
                bits |= bits << (v << (E-e))
        assert (bits >> (1 << (E-2))) & 1
    print("Odd classes, 12 through 19. One quarter attained.")
    count = 0
    for n in range(20, 220, 2):
        k = n.bit_length() - 1 + 10
        for p, W in enumerate(table(n)):
            e = certify(W, k, 12, 5000) or certify(W, k, 200, 50000)
            assert e is not None and e >= k, (n, p)
            count += 1
    assert count == 200
    print("200 interval certificates, both parities, even n from 20 to 218.")
    print("The same weights cover odd n from 21 to 219.")
    print("All grid points from 1/16 through 7/16 by complementation.")


if __name__ == "__main__":
    main()
