# 162 · Banks, Conjecture 1.1.1 - No strongly intersective polynomials of even degree with factorization shape (2, n−2)

**Status: Proved**

An irreducible quadratic times an irreducible polynomial of even degree at least four has no root modulo a positive density of primes. In particular, it cannot have a root modulo every positive integer.

The proof counts fixed points in the coset that exchanges the quadratic roots. An element of order a power of two forces a parity obstruction. The Chebotarev density theorem gives the primes.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the coset argument in finite permutation actions and the failure of the parity step in odd degree.
