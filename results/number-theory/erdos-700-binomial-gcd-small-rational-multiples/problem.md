# Erdős–Szekeres binomial gcd problem · Erdős #700(iii)

For each composite integer $n$ define

$$
 f(n)=\min_{2\le k\le\lfloor n/2\rfloor}\gcd\left(n,\binom nk\right).
$$

For every real $A>0$, is there a constant $C_A$ such that

$$
 f(n)\le C_A\,\frac{n}{(\log n)^A}
$$

for **every** composite $n$?

P. Erdős and G. Szekeres asked this question after (9) in *Some number theoretic problems on binomial coefficients*, Australian Mathematical Society Gazette **5** (1978), 97–99. It appears as the third question in [Thomas Bloom's catalogue, Problem #700](https://www.erdosproblems.com/700) and on [Erdős Ledger](https://erdosledger.com/).

## What the proof covers

Theorem 1 bounds the product of prime factors $q$ at which division of an exceptional $n$ by $q$ still leaves an exception.

For Theorem 2, replace the row by $m=an/d$, where $d$ divides $n$, $a$ and $d$ are coprime, and both are bounded by a fixed power of $\log n$. The proof bounds the least common multiple of the denominators for which even one composite row $m$ fails the estimate $f(m)\le m/(\log n)^A$. It allows a failure at $a=d=1$.

Theorem 3 bounds the fraction of failures in families of composite integers obtained by including or omitting rational factors independently. Theorem 4 treats geometric progressions. Both use the logarithm of each tested row. Neither excludes an individual exceptional row.

## Relation to earlier work

The [simultaneous digit theorem](https://itsdavis.com/solved-conjectures/results/erdos-700-binomial-gcd/digits/) of Cinna Davis and OpenAI Codex gives the input for Section 3. Its [separation estimate](https://itsdavis.com/solved-conjectures/results/erdos-700-binomial-gcd/separation/) concerns integer values near a finite Laurent expansion.

Their [divisor result](https://itsdavis.com/solved-conjectures/results/erdos-700-binomial-gcd/divisors/) permits the removal of one prime when $n/f(n)$ is at most a power of $\log n$ with exponent sufficiently close to one. For an arbitrary fixed exponent, it permits the removal of a bounded number of primes. The argument here uses a simultaneous congruence lemma to treat one prime for every fixed exponent. It also permits composite denominators and a choice of numerator for each denominator.

Sections 5 and 6 use the same digit theorem. The counting argument in Section 5.2 includes a proof of the required form of the Littlewood–Offord inequality.

These are written arguments. No independent review or formal verification is asserted.
