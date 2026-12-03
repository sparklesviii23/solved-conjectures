# Two restrictions on searches for three unit fractions

## Exact survivors of the first three offsets

Let p = 5s − 4 be prime. It is at least 11. Each of x = s, s+1, s+2 satisfies p < 5x ≤ 3p. Use the fixed-x equivalence proved in reduction.md. All three x fail if and only if the following conditions hold jointly.

1. Every prime factor of s is 1 modulo 4.
2. Every prime factor of (s+1)/2 is 1 modulo 9.
3. Every prime factor of s+2 is 1 modulo 14, with at most one exception, counted with multiplicity, that is 3 modulo 14.

The first condition is the offset-4 calculation in reduction.md. Given it, s ≡ 1 modulo 4. At offset 9 write x = s+1 = 2m with m odd. Since p = 5x−9 is prime greater than 3, x is prime to 9. A divisor v of x² with residue 7 modulo 9 solves 5v+1 ≡ 0. If m has a prime factor q of residue 2, 4, 5, 7 or 8 modulo 9, take respectively v = 4q², q², q², q, 2q. In each case v divides x² and is 7 modulo 9. If all prime factors of m are 1 modulo 9, x ≡ 2 and v can only be 1, 2 or 4. Both congruences require v ≡ 7, proving the second assertion.

At offset 14, x = s+2 is odd and coprime to 7 since p = 5x−14 is prime greater than 7. For q dividing x of residue 5, 9 or 11 modulo 14, take respectively v = q², q², q; each is 11 modulo 14 and solves 5v+1 ≡ 0. For q of residue 13 take v = x/q, so x+v = (q+1)v. Two prime factors q,h of residue 3, including q = h when q² divides x, give v = (qh)² ≡ 11. This exhausts the ways condition 3 can fail. If all factors are 1, x and v are both 1 modulo 14. If there is one exception of residue 3, then x ≡ 3 and the possible v are 1, 3 and 9. Neither case meets v ≡ −x or v ≡ 11. This proves necessity as well as sufficiency.

For p = 6301 the three factorizations are 1261 = 13·97, 1262 = 2·631, and 1263 = 3·421. The named factors are prime by trial division up to their square roots, as is 6301. The three exclusions therefore apply. At x = 1264 a solution is (1264,419184,104330496168). The single prime refutes universal coverage by the first three offsets. The exact remaining target on this prime class requires, for every simultaneous survivor above, t ≥ 3 with 5(s+t) ≤ 3p and a positive divisor v of (s+t)² meeting one of the two congruences from reduction.md. The scaling argument there handles composite inputs.

## No constant bound for a denominator of the form kp

For every K ≥ 1 there are arbitrarily large primes p ≡ 1 modulo 5 such that **no** three-term representation of 5/p contains kp with 1 ≤ k ≤ K. At least one denominator in any representation must be a multiple of p, since clearing denominators gives 5xyz = p(xy+xz+yz) and p ≠ 5. Thus a method that searches for a representation with a bounded multiplier cannot work universally, even if it leaves the other two denominators unrestricted.

Take M equal to 5 times the product of 5k−1 for 1 ≤ k ≤ K. There are arbitrarily large primes p ≡ 1 modulo M. Choose p > max(5,K). Suppose kp occurs. Put r = 5k−1, d = kp. The other two terms would sum to r/d. The positive factors A = ry−d and B = rz−d satisfy AB = k²p² and A ≡ B ≡ −kp modulo r. Since p > k, write A = a p^i and B = b p^(2−i), where i ranges from 0 to 2 and ab = k². As p ≡ 1 modulo r, a and b are still both congruent to −k. Then (a+k)/r and (b+k)/r are positive integers, and the divisor-pair identity gives a two-term unit-fraction representation of r/k = 5−1/k ≥ 4. Two positive unit fractions sum to at most 2. This contradiction holds simultaneously for all k ≤ K and permits repeated denominators. It makes no assumption on the factors of s and gives no obstruction to unbounded k.

The infinitude theorem used here is available in Mathlib as [Nat.exists_prime_gt_modEq_one](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/PrimesCongruentOne.html#Nat.exists_prime_gt_modEq_one). Both reductions in this note are written proofs. The auxiliary theorem cited from Mathlib does not constitute a kernel check of this note.
