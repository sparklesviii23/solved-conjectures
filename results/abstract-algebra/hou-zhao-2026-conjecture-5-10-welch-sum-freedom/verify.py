"""Check the Welch count and the wider conjecture in finite fields of small degree."""

from collections import Counter
from itertools import combinations
from math import gcd


def field(n):
    q = 1 << n
    # Search for a polynomial for which X has order 2^n-1.
    for modulus in range(q + 3, 2 * q, 2):
        exp = []
        t = 1
        for _ in range(q - 1):
            exp.append(t)
            t <<= 1
            if t >= q:
                t ^= modulus
            if t == 1:
                break
        if t == 1 and len(exp) == q - 1:
            break
    else:
        raise ValueError(n)
    log = [0] * q
    for i, t in enumerate(exp):
        log[t] = i
    return modulus, exp, log


def slopes(exp, log, i, j):
    """Use one representative per coset modulo F2. -1 denotes infinity."""
    period = len(exp)
    for x in range(2, period + 1, 2):
        a = exp[(log[x] << i) % period] ^ x
        b = exp[(log[x] << j) % period] ^ x
        if not a:
            if not b:
                yield None
                return
            yield -1
        else:
            yield exp[(log[b] - log[a]) % period] if b else 0


def sum_free(exp, log, i, j):
    seen = set()
    for s in slopes(exp, log, i, j):
        if s is None or s in seen:
            return False
        seen.add(s)
    return True


def kloosterman(exp, log, n):
    length = len(exp)
    trace = []
    for i in range(length):
        v = 0
        for j in range(n):
            v ^= exp[(i << j) % length]
        assert v in (0, 1)
        trace.append(v)
    return sum(1 if trace[i] == trace[-i] else -1 for i in range(length))


def verify(n):
    modulus, exp, log = field(n)
    q = 1 << n
    tested = 0
    progressions = {
        frozenset((b, (b + a) % n, (b + 2 * a) % n))
        for a in range(1, n)
        if gcd(n, a) == 1
        for b in range(n)
    }
    for i, j in combinations(range(1, n), 2):
        assert sum_free(exp, log, i, j) == (frozenset((0, i, j)) in progressions)
        tested += 1
    if n % 2 == 1 and n >= 5:
        sizes = Counter(slopes(exp, log, 1, n // 2))
        assert not set(sizes.values()) - {1, 3}
        blocks = sum(v == 3 for v in sizes.values())
        K = kloosterman(exp, log, n)
        assert 24 * blocks == q + 1 - 3 * K
        assert (blocks > 0) == (n >= 7)
        degree = 2 + 6 * blocks
        table = {5: 2, 7: 44, 9: 134, 11: 464, 13: 2186, 15: 7988}
        if n in table:
            assert degree == table[n]
        print(
            f"n={n:2d}  modulus={modulus:#x}  K={K:4d}  zero subspaces through 1={blocks:5d}  determinant roots={degree}"
        )
    return tested


if __name__ == "__main__":
    print(
        "Conjecture 5.11 parameter pairs checked through degree 17:",
        sum(verify(n) for n in range(3, 18)),
    )
