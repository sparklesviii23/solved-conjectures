"""Small finite-field comparisons for the formal elliptic series."""

from collections import defaultdict
from functools import lru_cache

DEPTH = 4
ORDER = 4
CORE = 7
ONE = (1,) + (0,) * DEPTH


def partitions(size, limit):
    if size == 0:
        yield ()
        return
    for top in range(min(limit, size), 0, -1):
        for rest in partitions(size - top, top):
            yield (top,) + rest


def core_and_hooks(part, r):
    n = len(part)
    # Finite beta-set. Slide each runner down to its first available levels.
    beads = [x + n - i - 1 for i, x in enumerate(part)]
    low = []
    for residue in range(r):
        count = sum(b % r == residue for b in beads)
        low.extend(residue + r * k for k in range(count))
    core = tuple(
        v - n + i + 1 for i, v in enumerate(sorted(low, reverse=True)) if v > n - i - 1
    )
    hooks = []
    for i, w in enumerate(part):
        for j in range(w):
            a = w - 1 - j
            l = sum(x > j for x in part[i + 1 :])
            if (a + l + 1) % r == 0:
                hooks.append((a, l))
    assert len(hooks) * r + sum(core) == sum(part)
    return core, hooks


def compare(r, M, u, x, y):
    # All polynomial operations below are in F_M[p] modulo p^(DEPTH+1).
    def multiply(A, B):
        return tuple(
            sum(A[j] * B[i - j] for j in range(i + 1)) % M for i in range(DEPTH + 1)
        )

    def divide(A, B):
        unit = pow(B[0], -1, M)
        result = []
        for i, v in enumerate(A):
            result.append(
                (v - sum(result[i - j] * B[j] for j in range(1, i + 1))) * unit % M
            )
        return tuple(result)

    def theta(z):
        f = ((1 - z) % M,) + (0,) * DEPTH
        for j in range(1, DEPTH + 1):
            for t in (z, pow(z, -1, M)):
                f = tuple(
                    (a - (t * f[i - j] if i >= j else 0)) % M for i, a in enumerate(f)
                )
        return f

    def ratio(c, z):
        return divide(theta(c * z % M), theta(z))

    @lru_cache(None)
    def term(a, l):
        w = pow(x, a + 1, M) * pow(y, -l, M) % M
        z = pow(x, -a, M) * pow(y, l + 1, M) % M
        h = pow(u, -1, M)
        value = multiply(ratio(u, pow(w, -1, M)), ratio(h, z))
        assert value == tuple(v * u % M for v in multiply(ratio(h, w), ratio(h, z)))
        return value

    sums = defaultdict(lambda: [0] * (DEPTH + 1))
    count = 0
    for n in range(r * ORDER + CORE + 1):
        for part in partitions(n, n):
            core, hooks = core_and_hooks(part, r)
            if sum(core) > CORE or len(hooks) > ORDER:
                continue
            val = ONE
            for pair in hooks:
                val = multiply(val, term(*pair))
            coeff = sums[core, len(hooks)]
            for j, v in enumerate(val):
                coeff[j] = (coeff[j] + v) % M
            count += 1
    cores = {a for a, n in sums}
    for a in cores:
        assert sums[a, 0] == list(ONE)
        for n in range(ORDER + 1):
            assert (a, n) in sums and sums[a, n] == sums[(), n]
    return len(cores), count


if __name__ == "__main__":
    for data in [(1000000007, 5, 2, 3), (1000000009, 13, 7, 11)]:
        print("prime, u, t1, t2", data)
        for r in range(1, 6):
            cores, n = compare(r, *data)
            print("r", r, "cores", cores, "partitions", n)
    print("All comparisons passed through T^4 and p^4.")
