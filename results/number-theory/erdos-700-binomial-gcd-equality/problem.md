# Erdős–Szekeres binomial gcd problem · Erdős #700(i)

For a composite integer $n$, put

$$
 f(n)=\min_{2\le k\le\lfloor n/2\rfloor}
                 \gcd\left(n,\binom nk\right).
$$

Let $P(n)$ be the largest prime divisor of $n$. Characterize the integers for which $f(n)=n/P(n)$.

The source is P. Erdős and G. Szekeres, *Some number theoretic problems on binomial coefficients*, Australian Mathematical Society Gazette **5** (1978), 97–99. The largest-prime formulation above follows [Thomas Bloom's catalogue, Problem #700](https://www.erdosproblems.com/700) and [Erdős Ledger](https://erdosledger.com/).

## Conventions and scope

The largest prime-power divisor $Q(n)$ can exceed $P(n)$. For example, $P(12)=3$, $Q(12)=4$ and $f(12)=3$. The [proof](PROOF.md) also gives the equality test with $Q(n)$ in the denominator. For pure prime powers it gives the value directly.

The classification is an arithmetic decision criterion. It uses a finite list of divisors, tables of permitted residues, and endpoints of intervals from larger prime powers. It also gives a finite-state criterion for each fixed cofactor of a sufficiently large prime.

The other questions on the catalogue page concern infinitely many values above $\sqrt n$ and a uniform bound by $n/(\log n)^A$ for each fixed $A>0$. This entry concerns part (i) alone. The catalogue credits a prior answer to part (ii). The algorithmic running time in Section 4 is a bound on the work required to compute $f(n)$. It gives no such pointwise bound on $f(n)$ in part (iii).

## Related results

The factorial valuation formula and the bound from a single prime power are classical. [Yi Yu](https://zenodo.org/records/24733426) treats equality for a set of primes of relative density one with a growing range of cofactors. [Jonathan Agustin](https://zenodo.org/records/25118987) gives a digit classification for cofactor six and a sufficient congruence for a fixed cofactor. The criterion here applies to every composite integer and allows the cofactor to exceed the largest prime.
