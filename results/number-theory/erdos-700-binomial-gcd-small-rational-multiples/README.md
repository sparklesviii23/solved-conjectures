# 466 · Erdős Problem #700 - The binomial gcd bound after division by one prime (part iii)

**Status: Partially proved**

For a composite integer $m$, let $f(m)$ be the minimum of $\gcd(m,\binom mk)$ for $2\le k\le m/2$. Erdős and Szekeres asked whether $f(n)\ll_A n/(\log n)^A$ holds for every composite $n$ and each fixed $A>0$.

## Result

Fix $A>0$ and put $L=\log n$. Suppose a sufficiently large $n$ fails the bound $f(n)\le n/L^A$. It has at least $L/(A\log L)$ distinct prime divisors.

For each prime $q\mid n$, test the bound at the row $n/q$, with the same $L$. The product of all primes that fail this test is at most $L^{C_A}$. Thus division by a single prime gives the bound for all but $O_A(\log L/\log\log L)$ of the prime divisors.

A second theorem treats small rational multiples $an/d$. It bounds the number of denominators that can give a failure for even one allowed numerator.

**The original pointwise question remains open here.** The proof permits an exception at $n$ itself.

[Problem and prior results](problem.md) · [Written proof](PROOF.md)
