# The cube-root sieve for a prescribed Goldbach input

Fix an even n ≥ 10. Put z = floor((n−2)^(1/3)). Let S(n) count primes p between 2 and n/2 inclusive for which every prime factor of n−p exceeds z. Write G(n) for the number of unordered Goldbach representations (allow equality). Define

    D(n) = #{prime pairs (r,s) : z < r ≤ s, n/2 ≤ rs ≤ n−2, n−rs prime}.

Then **G(n) = S(n) − D(n)**. Indeed n/2 ≤ n−p ≤ n−2 and n/2 > z, so every prime complement survives. A composite survivor has exactly two prime factors with multiplicity: three would give n−p ≥ (z+1)^3 > n−2. Unique factorization assigns each such complement to exactly one pair in D, including a square exactly once. The cutoff includes primes equal to the cube root. The interval includes p=n/2. For n=4,6,8 direct witnesses are 2+2, 3+3, 3+5. Thus the original Lean claim is equivalent to D(n)<S(n) for every even n ≥ 10.

## Trying to bound D without testing primality of n−rs

Restrict the proposed estimate to n=2^k, k ≥ 4. All counted complements rs are odd, so n−rs is odd and coprime to n. Let U count the same pairs as D after replacing primality of n−rs by these two conditions. This gives D ≤ U on the stated family. It would suffice there to have U < S. At n=1024 the counts are z=10, S=31, D=9, U=42, G=22. Hence the proposed bound fails even with disjoint composite classes.

In fact U exceeds S for every sufficiently large power of two. Here are the estimates, with natural logarithms.

* S=o(n/log n). Fix a finite set F of odd primes and W their product. Eventually every member is ≤ z. Except for p dividing W, a survivor occupies a unit residue class modulo W avoiding n modulo each r in F. Since n is a power of two, n is a unit modulo W. By the Chinese remainder theorem the permissible fraction of unit classes is exactly the product over F of (1−1/(r−1)). The fixed-modulus prime number theorem bounds the limsup of S/π(n/2) by this fraction. Uniformity over the varying residue of n follows because W is fixed and has finitely many classes. The bound can be made arbitrarily small by divergence of the reciprocal prime sum. Choose F before taking the limit.
* U ≥ c n/log n for some absolute c>0 and all large powers of two. Use primes n^(7/20) ≤ r ≤ n^(2/5) and primes n/(2r) ≤ s ≤ 3n/(4r). These satisfy r>z, s>r and all product and parity conditions for large n. For y=n/(2r) the ordinary prime number theorem gives at least c₁ y/log y primes in [y,3y/2], uniformly here because the smallest y tends to infinity. Hence each r contributes at least c₂ n/(r log n). The sum of 1/r in the stated interval is bounded below by a positive constant: fit disjoint dyadic blocks (t,2t] starting at t=n^(7/20); there are floor(log₂(n^(1/20))) blocks, each contributing at least c₃/log n by the same prime number theorem. Ordering r<s ensures distinct products.

These estimates rule out absorbing the cost of discarded primality by better counting of the same relaxed pairs. They leave the sign of S−D open. The universal identity and asymptotic estimates are written proofs. The numerical witness was independently counted by enumerating p and trial factoring n−p, after first enumerating r,s by Eratosthenes.

The analytic inputs are standard. See [Rudnick on the fixed-modulus prime number theorem](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf) and [Kedlaya on the divergence of prime reciprocals](https://kskedlaya.org/ant/frontmatter-5.html). The [catalogue statement](https://lefttosolve.com/p/GoldbachConjecture.goldbach) and claim.lean require every prescribed even input greater than two. This reduction does not use any unproved catalogue estimates.
