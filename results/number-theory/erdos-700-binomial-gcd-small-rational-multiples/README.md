# 466 · Erdős Problem #700 - The binomial gcd bound after division by one prime (part iii)

**Status: Partially proved**

For a composite integer $m$, let $f(m)$ be the minimum of $\gcd(m,\binom mk)$ for $2\le k\le m/2$. Erdős and Szekeres asked whether $f(n)\ll_A n/(\log n)^A$ holds for every composite $n$ and each fixed $A>0$.

## Result

Fix $A>0$ and put $L=\log n$. Suppose a sufficiently large $n$ fails the bound $f(n)\le n/L^A$. It has at least $L/(A\log L)$ distinct prime divisors.

For each prime $q\mid n$, test the bound at the row $n/q$, with the same $L$. The product of all primes that fail this test is at most $L^{C_A}$. Thus division by a single prime gives the bound for all but $O_A(\log L/\log\log L)$ of the prime divisors.

A second theorem treats all composite rows $m=an/d$ with $d$ dividing $n$, $a$ and $d$ coprime, and $1\le a,d\le L^B$ for any fixed $B>0$. There is one divisor $H$ of $n$ with $H\le L^{C(A,B)}$ such that $f(m)\le m/L^A$ whenever $d$ does not divide $H$.

**The original pointwise question remains open here.** The proof permits an exception at $n$ itself.

[Problem and prior results](problem.md) · [Written proof](PROOF.md)
