## Turn 1

The binary Goldbach target remains open in this job. The supplied goldbach_large_summands chooses the even input after a threshold is given. The supplied goldbach_small_prime_obstruction excludes bounded choices of a smaller summand. Neither provides the two primes for each prescribed input. The catalogue credits @nisbenz for a separate reduction and marks its finite base through 50000 proved, with two remaining estimates open.

For every even input ≥ 10 the exact sieve criterion in sieve-obstruction.md includes diagonal pairs and has no prime-divisor exceptions. Counting the exclusions with multiplicity fails even after any fixed finite preliminary sieve. At 2310002 the four-divisor obstruction was independently reproduced by Eratosthenes and trial division. The asymptotic extension is a written deduction from the fixed-modulus prime number theorem.

Next split at (n−2)^(1/3), remove small factors exactly, and count surviving composite complements as semiprimes with ordered factors. A pointwise upper bound strictly below the survivor count is missing. No full proof or admissible counterexample is ready for GitHub. No target tactics or settled-claim publication manifest is justified.

## Turn 2

The cube-root split gives an exact reduction for every admissible input. Above the three base cases, primality of both summands is equivalent existentially to the strict count inequality S>D in cube-reduction.md. Squares are counted once, and midpoint pairs are included. Replacing primality of n−rs by oddness and coprimality already fails at 1024 (42 relaxed pairs against 31 survivors). The written asymptotic argument proves this relaxation fails for all sufficiently large powers of two. An independent trial-division run confirmed the finite witness; the new written results have no Lean kernel check.

Next sieve n−rs as well through z=floor((n−2)^(1/3)), retaining prime values ≤z separately. Identify the exact excess over D contributed by pairs of semiprimes and test whether that excess is always smaller than G. No pointwise estimate proving S>D or counterexample to Goldbach was obtained. The exact target remains open and has no tactics submission or publication-ready decision of proved/disproved.

## Turn 3

Relaxing the smaller summand by the same cube-root sieve costs exactly E, the number of unordered rough-semiprime pairs. The resulting certificate margin equals G−E. Its dyadic total over even X<n≤2X is asymptotic to (3/4)(1−(log 2)^2)X²/log² X. This written argument includes the moving cutoff, midpoint, squares and parity. Independent exact enumerations agreed for every reported aggregate through 4096. No failing certificate occurred in that range.

The catalogue and claim.lean ask about each prescribed even n>2. The checked local prior lemmas recorded above and this new mean estimate do not control exceptions. The next step is to separate the exact diagonal and examine the pointwise signed convolution on nonzero Fourier frequencies, where a mean estimate supplies no bound. No full proof, admissible counterexample, new target tactics or GitHub-ready resolution resulted. The analytic argument was not kernel-checked.

## Turn 4

For every sufficiently large even n, the zero Fourier mode plus the exact midpoint correction fails to dominate the total absolute nonzero tail. In the M=2n padding the same failure holds for any o(log n) individually retained modes. At multiples of 8 ≥16 even retaining every mode of denominator dividing n cannot certify strict positivity by this bound, since their phases agree at the empty sum 0. fourier-obstruction.md contains both written proofs. Independent sieve and trial-division counts at 1024 reproduce the integer certificate in fourier-witness.json.

The unresolved step remains a pointwise lower bound on the signed sum at n. Next test signed differences of adjacent even and odd frequencies before estimating a remainder. The local source and claim.lean quantify over every even n>2 and allow diagonal pairs. The prior catalogue reduction and the local checked lemmas recorded above leave the same quantifier open. This turn obtained no target proof, admissible counterexample, or Lean tactics candidate. The full claim is not ready for publication.
