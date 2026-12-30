# 466 · Erdős Problem #700 - The binomial gcd bound for prime deletions and geometric progressions (part iii)

**Status: Partially proved**

For a composite integer $m$, let $f(m)$ be the minimum of $\gcd(m,\binom mk)$ for $2\le k\le m/2$. Erdős and Szekeres asked whether $f(n)\ll_A n/(\log n)^A$ holds for every composite $n$ and each fixed $A>0$.

## Division by a prime

Fix $A>0$ and put $L=\log n$. Suppose a sufficiently large $n$ fails the bound $f(n)\le n/L^A$. It has at least $L/(A\log L)$ distinct prime divisors.

For each prime $q\mid n$, test the bound at the row $n/q$, with the same $L$. The product of all primes that fail this test is at most $L^{C_A}$. Thus division by a single prime gives the bound for all but $O_A(\log L/\log\log L)$ of the prime divisors.

A second theorem treats all composite rows $m=an/d$ with $d$ dividing $n$, $a$ and $d$ coprime, and $1\le a,d\le L^B$ for any fixed $B>0$. There is one divisor $H$ of $n$ with $H\le L^{C(A,B)}$ such that $f(m)\le m/L^A$ whenever $d$ does not divide $H$.

## Multiplication and geometric progressions

For this test, a term $m$ fails if $f(m)>m/(\log m)^A$. Consider a nonconstant geometric progression of $N$ composite integers. Let $M$ be its largest term. Let $H$ be the larger of the numerator and denominator of the common ratio in lowest terms.

If all terms fail the estimate and $N$ is sufficiently large, then $H^{N-1}$ is at most a fixed power of $\log M$. In particular, this bounds the ratio of the largest term to the smallest. The constants depend only on $A$.

The proof also bounds the fraction of failures. That fraction tends to zero if both $N$ and $N\log H/\log\log M$ tend to infinity. A separate theorem permits different multipliers, each of which can be included or omitted. Repetitions and cancellations are allowed under the stated size conditions.

**The original question remains open here.** These bounds allow an isolated failure at $n$ itself. They give no proof that every composite integer satisfies the requested estimate.

[Problem and prior results](problem.md) · [Written proof](PROOF.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
