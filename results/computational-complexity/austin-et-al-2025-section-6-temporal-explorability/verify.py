"""Finite tests for the group program, CRT arithmetic and parity tour."""

from itertools import permutations, product
from math import prod


I = tuple(range(5))


def multiply(*ps):
    v = I
    for p in ps:
        v = tuple(p[x] for x in v)
    return v


def inverse(p):
    return tuple(p.index(x) for x in I)


def cycle(p):
    return p != I and multiply(*([p] * 5)) == I


cycles = [p for p in permutations(I) if cycle(p)]
pairs = {}
for a in cycles:
    for b in cycles:
        c = multiply(a, b, inverse(a), inverse(b))
        if cycle(c):
            pairs[c] = a, b


def nand(bits):
    if len(bits) == 1:
        return bits[0]
    h = len(bits) // 2
    return not (nand(bits[:h]) and nand(bits[h:]))


def read(bits, target, j):
    inv = False
    length = len(bits) ** 3
    while length > 1:
        length //= 8
        k, j = divmod(j, length)
        if inv:
            k = 7 - k
        if k == 0:
            return (
                (inverse(target) if inv else target)
                if j == (length - 1 if inv else 0)
                else I
            )
        if k >= 5:
            return I
        side = k % 2
        target = pairs[target][side]
        inv ^= k >= 3
        h = len(bits) // 2
        bits = bits[h:] if side else bits[:h]
    return (inverse(target) if inv else target) if bits[0] else I


def check_words():
    assert len(cycles) == len(pairs) == 24
    count = 0
    letters = 0
    for d in range(4):
        for bits in product([False, True], repeat=2**d):
            for target in cycles if d <= 2 else cycles[:1]:
                v = tuple(x == target[0] for x in I)
                for j in reversed(range(8**d)):
                    p = read(bits, target, j)
                    v = tuple(v[p[x]] for x in I)
                    letters += 1
                expected = target if nand(bits) else I
                assert v == tuple(expected[x] == target[0] for x in I)
                count += 1
    print(
        len(cycles),
        "target cycles,",
        count,
        "NAND words,",
        letters,
        "letters read in reverse game order",
    )


def check_residues():
    primes = [2, 3, 5, 7, 11]
    L = prod(primes)
    schedule = [any(t % p == 0 for p in primes) for t in range(L)]
    for p in primes:
        assert any(schedule[t] != schedule[(t + L // p) % L] for t in range(L))
    R = 16
    steps = 2
    ticks = R * steps + 2
    span = 5
    block = span * ticks
    for j in range(L):
        buf = {}
        for k in range(1, R * steps + 1):
            t = j * block + span * (ticks - 1 - k) + (k % span)
            index, inner = divmod(t, block)
            tick = ticks - 1 - inner // span
            m = 2 + (tick - 1) % R
            q, h = divmod(index, m)
            assert m == 2 + (k - 1) % R
            assert h == j % m
            z = sum((q if m >> i & 1 else 0) << i for i in range(R.bit_length()))
            assert z + h == j
            buf[m] = h
        Z = sum((buf[p] * pow(L // p, -1, p) % p) * (L // p) for p in primes)
        assert Z % L == j
    print(
        "least period", L, "and", L * steps * R, "clock reads with CRT reconstruction"
    )


def attractor(arena, owners, winning, expand):
    while True:
        extra = set()
        for v in arena:
            test = any if owners[v[0]] else all
            if test(u in winning for u in expand(v)):
                extra.add(v)
        if not extra - winning:
            return winning
        winning |= extra


def test_tours():
    # Total two-vertex games of period two, both owners chosen separately.
    n = 2
    count = 0
    for vec in product(range(1, 4), repeat=4):
        for own in product((False, True), repeat=n):

            def normal(v):
                x, t = v
                return [(y, 1 - t) for y in range(n) if (vec[x * 2 + t] >> y) & 1]

            won = attractor(
                list(product(range(n), range(2))), own, {(0, 0), (0, 1)}, normal
            )

            def tour(v):
                x, t, mask = v
                if x < n:
                    if t % 2:
                        nxt = [x + n]
                    elif x == 0:
                        nxt = [0]
                    else:
                        nxt = [y + n for y, _ in normal((x, t // 2))]
                else:
                    nxt = [x - n] if t % 2 else [(x - n + 1) % n]
                return [(y, (t + 1) % 4, mask | 1 << y) for y in nxt]

            arena = list(product(range(4), range(4), range(16)))
            goals = {v for v in arena if v[2] == 15}
            tourwon = attractor(arena, own + (False, False), goals, tour)
            for x in range(n):
                assert ((x, 0) in won) == ((x, 0, 1 << x) in tourwon)
                count += 1
    print(count, "initial positions compared by full finite attractors")


if __name__ == "__main__":
    check_words()
    check_residues()
    test_tours()
