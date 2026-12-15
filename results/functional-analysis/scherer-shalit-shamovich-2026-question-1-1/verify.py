"""Check the compressed spatial matrix entries after the factor permutation."""

from itertools import product
from math import prod

A = (((1, -2), (0, 1)), ((0, 1), (3, -1)))
Q = (((0, 2), (1, 2)), ((2, -1), (1, 0)))
count = 0
for n in range(1, 5):
    words = list(product(range(2), repeat=n))
    for a, b, c, d in product(words, repeat=4):
        # Rows (a,c), columns (b,d) of the compressed sum.
        x = sum(
            prod(A[w[n - 1 - i]][a[i]][b[i]] * Q[w[i]][c[i]][d[i]] for i in range(n))
            for w in words
        )
        y = prod(
            sum(A[j][a[n - 1 - i]][b[n - 1 - i]] * Q[j][c[i]][d[i]] for j in range(2))
            for i in range(n)
        )
        assert x == y
        count += 1
print("Integer entries checked in powers one through four:", count)
