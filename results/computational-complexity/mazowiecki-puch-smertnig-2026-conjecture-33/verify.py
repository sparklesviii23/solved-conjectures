"""Singular products with moving images and kernels. All checks use integers."""

from itertools import product


def mul(A, B):
    return tuple(
        tuple(sum(u * v for u, v in zip(row, col)) for col in zip(*B)) for row in A
    )


def chain(seq):
    it = iter(seq)
    ans = next(it)
    for M in it:
        ans = mul(ans, M)
    return ans


def det(L):
    return L[0][0] * L[1][1] - L[1][0] * L[0][1]


parameters = [(1, 0, 1, 0, 0), (2, 1, 3, 5, 1), (-3, 2, 1, 4, -2)]
P = [((d, f), (0, e), (0, b)) for d, f, e, a, b in parameters]
Q = [((1, 0, a), (0, 1, 0)) for d, f, e, a, b in parameters]
M = [mul(p, q) for p, q in zip(P, Q)]
X, Y = P[0], Q[0]


def hat(A):
    return chain((Y, A, X))


def edge(i, j):
    return mul(Q[i], P[j])


count = 0
for n in range(1, 8):
    for w in product(range(len(M)), repeat=n):
        A = chain(M[i] for i in w)
        L = hat(A)
        assert det(L)
        edges = [edge(i, j) for i, j in zip(w, w[1:])]
        assert all(e[1][0] == 0 for e in edges)
        assert A == chain([P[w[0]], *edges, Q[w[-1]]])
        assert L == chain([hat(M[w[0]]), *edges])
        if edges:
            R = chain(edges)

            # Sum paths with one strict index increase.
            def straight(lo, hi, k):
                ans = 1
                for e in edges[lo:hi]:
                    ans *= e[k][k]
                return ans

            assert R[0][1] == sum(
                straight(0, j, 0) * e[0][1] * straight(j + 1, len(edges), 1)
                for j, e in enumerate(edges)
            )
        count += 1
print(count, "singular products with stable rank two")
# A nilpotent shift with stable rank zero needs a product before rank is zero.
J = ((0, 1, 0), (0, 0, 1), (0, 0, 0))
assert mul(J, J)[0][2] == 1
assert all(x == 0 for row in chain([J] * 3) for x in row)
print("Nilpotent transient checked.")
