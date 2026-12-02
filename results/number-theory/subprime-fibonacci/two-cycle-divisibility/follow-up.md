# A Fermat-prime characterization for subprime two-cycles

**Pomirleanu Vlad-Andrei · 2 December 2026**

We use the [two-cycle divisibility and classification theorem](README.md) for the recurrence that divides composite predivision inputs by their least prime factor in absolute value. Let a be the most-recent-term coefficient, b the previous-term coefficient. A two-cycle is counted up to rotation; a sign reversal is a different cycle unless already obtained by rotation.

## Powers of two

For |a|=2^s, s≥1, an unequal-magnitude exact two-cycle exists for some integer b **if and only if 4^s+1 is prime**. When one exists, necessarily b=1. More precisely, the cycles are (x, ax) with |x|≥2 and every prime factor of |x| at least 4^s+1.

Proof. In the unequal-magnitude classification, rotate so y=t x, with integral |t|≥2. Write a=k t, k>0. The output divisors are p=b+k and q=b+k t², both primes, and p≤lpf(|t|). Since |t| divides 2^s, it is even and p=2. Then q=2+k(t²−1)>2 is prime, so q is odd and k is odd. The only odd positive divisor of 2^s is 1, hence k=1, t=a and b=1. This gives q=4^s+1. Conversely if this q is prime, every x with the stated least-factor condition yields the cycle: the inputs are 2ax and qx, and the actual least prime divisors are 2 and q, respectively. If 2s has an odd divisor d>1 then 2^(2s)+1 factors as X^d+1 for X=2^(2s/d), so a qualifying q must be a Fermat prime. This is a characterization, not a claim that the Fermat primes are known exhaustively.

## Arbitrarily negative previous-term coefficients

For any prime q≡5 mod 6 with q≥11, take k=(q−2)/3, a=2k, b=2−k. Then (q,2q) is an exact two-cycle, because its inputs are 4q and q² and their least prime factors are 2 and q. The previous-term coefficients in this family are unbounded below. Indeed, if the primes congruent to 5 modulo 6 formed a finite list with product P, a prime factor of 6P−1 would be 5 modulo 6 (otherwise the product would be 1 modulo 6), and it cannot divide P.

## Counting for fixed coefficients

For fixed a≠0 and b, test the finitely many signed divisors t of a with |t|≥2 and a/t>0. Keep just those with p=b+a/t and q=b+(a/t)t² both prime and p≤lpf(|t|). For each surviving t, the number of cycles of that type, with both entries of magnitude at most X, is
  2 floor(X/|t|) ∏_(prime ℓ<q)(1−1/ℓ) + O_q(1).
There are two signs for the smaller-magnitude entry; that entry has magnitude from 2 through floor(X/|t|) and is coprime to the fixed product of primes below q. Counting full residue periods gives the formula. Distinct signed t never double-count a cycle because the smaller-magnitude entry is unique. The equal-magnitude branch is independent and is covered by Theorem 2 of the [source paper](https://sites.math.rutgers.edu/~zeilberg/EM26/SubPrime.pdf#page=3).

[Exact supporting replay](verify-follow-up.js). This is a consequence of the proved period-two classification, not a solution of the paper's arbitrary-period conjecture or Conway's eventual-cycling question.
