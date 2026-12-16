"""Enumerate normalized symmetric matrices over F4 using x^2+x+1."""

from itertools import combinations, permutations, product


def mul(a, b):
    # omega is represented by 2, and omega squared by 3
    return (a if b & 1 else 0) ^ ((0, 2, 3, 1)[a] if b & 2 else 0)


def det(M, R, C):
    val = 0
    for perm in permutations(C):
        # Signs coincide in characteristic two.
        part = 1
        for i, j in zip(R, perm):
            part = mul(part, M[i][j])
        val ^= part
    return val


def power(S):
    for r in range(len(S) + 1):
        yield from combinations(S, r)


def independent(M, i, j, K):
    return not det(M, (i,) + K, (j,) + K)


def statements(n):
    for i, j in combinations(range(n), 2):
        for K in power(sorted(set(range(n)) - {i, j})):
            yield i, j, K


def classify(n):
    pairs = list(combinations(range(n), 2))
    ans = {}
    count = 0
    for entries in product((0, 2, 3), repeat=len(pairs)):
        matrix = [[int(i == j) for j in range(n)] for i in range(n)]
        for (i, j), v in zip(pairs, entries):
            matrix[i][j] = matrix[j][i] = v
        if not all(det(matrix, S, S) for S in power(range(n))):
            continue
        count += 1
        pattern = frozenset(
            (i, j, K) for i, j, K in statements(n) if independent(matrix, i, j, K)
        )
        small = frozenset(t for t in pattern if len(t[2]) <= 1)
        assert ans.setdefault(small, pattern) == pattern
        for i, j, k in permutations(range(n), 3):
            a = matrix[i][j]
            b = matrix[i][k]
            c = matrix[j][k]
            if a and b:
                assert (a == b) == (
                    c == 0 or independent(matrix, j, k, (i,)) or a == b == c
                )
    print(
        "order",
        n,
        "candidates",
        3 ** len(pairs),
        "regular",
        count,
        "patterns",
        len(ans),
    )
    return frozenset(ans.values())


def path_minor(V, conditioned):
    return frozenset(
        (i, j, K)
        for i, j, K in statements(len(V))
        if not set(range(V[i] + 1, V[j])) <= set(conditioned) | {V[k] for k in K}
    )


if __name__ == "__main__":
    for a, b, c in product(range(4), repeat=3):
        assert mul(a, b ^ c) == mul(a, b) ^ mul(a, c)
        assert mul(a, mul(b, c)) == mul(mul(a, b), c)
        assert mul(a, b) == mul(b, a)
    patterns = [classify(n) for n in range(5)]
    assert path_minor(range(4), ()) not in patterns[4]
    tested = 0
    for labels in product(range(3), repeat=4):
        V = [i for i, t in enumerate(labels) if t == 0]
        if len(V) < 4:
            conditioned = [i for i, t in enumerate(labels) if t == 1]
            assert path_minor(V, conditioned) in patterns[len(V)]
            tested += 1
    print("Four-vertex path rejected. Proper labelled minors accepted:", tested)
