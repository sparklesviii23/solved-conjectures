# Proof queue

Updated 2026-11-30 11:52 EST

## 01-sierpinski · parked

Model: `gpt-6.2-astra`  
Turns started: 5  
Workspace: [files](jobs/01-sierpinski/)

Research route: 1/5 · rotations: 0 · last assessment: general_progress

Turn 1. The fixed claim remains open here. Prime scaling and the two-congruence equivalence in reduction.md reduce the full target to p = 5s − 4 prime with all prime factors of s congruent to 1 modulo 4. For each such p we still need a positive offset t and a divisor v of (s+t)² satisfying one of the two congruences in the stated interval. The first two admissible denominators both fail at p = 181. A third one gives a verified arithmetic identity. Next, test whether adding offset R = 14 covers simultaneous failures of R = 4,9, or give a prime with certified failure at all three.

Publication audit: the linked Left to Solve page could not be fetched. Compared problem.md and the rational Lean definition with the Formal Conjectures catalogue (sources in reduction.md). Positivity, repeated denominators, n = 2, exceptional p = 5, scaling to composites and the difference between fixed-x failure and an admissible counterexample were audited. The reduction has a written proof and independent finite arithmetic tests. No proof or counterexample for the full target was obtained, no full-target tactics were submitted, and neither publication decision applies. The work is not ready to share as a resolution.

Turn 2. Universal coverage by offsets 4,9,14 fails at p = 6301. offset-obstructions.md identifies all simultaneous failures by the prime factors of s, (s+1)/2 and s+2. On those primes the exact remaining implication is existence of an admissible offset t ≥ 3 and divisor v of (s+t)². A second written result rules out every constant bound K on the multiplier k of a p-divisible denominator in a universal construction. The two obstructions have separate quantifiers. Next try choosing an offset from divisors of p²+5 by setting v=x², and identify its precise failure condition before adding other choices of v.

Publication audit for turn 2: checked the original n ≥ 2 statement in claim.lean against problem.md, the turn-1 attribution and prior-work references, and retained the positive, possibly repeated denominator convention. The exceptional p=5 and scaling step are covered in reduction.md. The mandatory multiple-of-p argument uses p ≠ 5. Removing powers of p in the multiplier proof covers exponents 0,1,2, including repeated factors. The 6301 exclusions were replayed independently and that same prime has an exact decomposition. No counterexample to the fixed claim or proof of the remaining implication has been obtained. The written proofs have not been kernel-checked. No full-target tactics or publication decision of proved/disproved are warranted.

Turn 3. Both v=x² branches fail on p=6301 for every one of the 2520 admissible x, despite freedom to vary R. For every three-offset survivor, this simultaneous failure is equivalent to all prime factors of (p+5)/6 and (p²+5)/6 being 1 modulo 5. The unrestricted complementary-divisor parameter m=x²/v gives a proved equivalent target in variable-offset.md. On the joint survivors we need m ≥ 2 and a positive divisor R ≤ 2p of p+5m or p²+5m, with R ≡ −p modulo 5L(m). The choice m=4 works on 6301. Next test whether it works on every joint survivor by classifying divisors of p+20 and p²+20 modulo 10.

Publication audit: the fixed rational statement and the catalogue attribution recorded in reduction.md remain applicable, including repeated denominators. Scaling, p=2 and p=5 were handled there. The turn-3 restriction to three-offset survivors is essential for divisibility of p+5 by 6. Bounds on x, possible composite R, R=1 and the prime valuations in L(m) are included in the written proof. The decisive numerical exclusions and the positive triple were independently replayed; no new general theorem was kernel-checked. Existence of a suitable pair (m,R) on the full remaining prime set is unproved. The fixed claim remains open here and is not ready to share as settled. No full-target tactics candidate or publication.json declaring a resolution.

Turn 4. Prime 5787181 refutes universal coverage by the three offsets together with m=1 and m=4. The two m=4 branches now have an exact prime-factor exclusion. A variable choice m=x gives R=29 and a verified triple at this same prime. four-and-ratio.md proves a characterization for all c of decompositions containing two denominators in ratio cp. On residual primes the c=1 and c=2 tests fail precisely when all prime factors of (p+1)/2 are 1 modulo 5 and all prime factors of (2p+1)/3 are 1 modulo 10, respectively. The precise next test is whether these two failures can coincide with all earlier obstructions. On any such primes the original existence implication is still required.

Publication audit: compared the fixed n≥2 rational claim in claim.lean to problem.md and the catalogue attribution and prior work cited in reduction.md. The failure is for a restricted implication. Independent integer replay verifies the same prime has a decomposition. The ratio proof permits repeated denominators and checks both possible divisibilities of the third denominator after scaling by c. Earlier scaling to composites and the p=5 boundary remain applicable. The written universal lemmas have not been kernel-checked. The full target remains open here, with no full-target tactics or publication.json declaring a resolution.


## 02-goldbach · parked

Model: `gpt-6.2-astra`  
Turns started: 4  
Workspace: [files](jobs/02-goldbach/)

Research route: 1/5 · rotations: 0 · last assessment: general_progress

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


## 03-legendre · parked

Model: `gpt-6.2-astra`  
Turns started: 4  
Workspace: [files](jobs/03-legendre/)

Research route: 1/5 · rotations: 0 · last assessment: general_progress

# Turn 1

The fixed Legendre claim remains open in this job. GapReduction.lean gives an exact reduction to consecutive primes. For p<q consecutive and s=Nat.sqrt p, require q<(s+2)². A pair failing this test necessarily satisfies q−p≥2s+5. Thus only gaps at least that large require the exact square-crossing test. The n=1 interval uses 2, and the proof handles both strict endpoints.

The supplied unbounded-family theorem leaves the index free. The supplied obstruction rules out a fixed prefix of offsets. No proof or admissible counterexample for the full target was obtained. Only the research lemmas are submitted to the local Lean compiler. The harness templates have no tactics candidate. See research.md for the source audit, bibliographic comparison and Lean replay.

Next test whether a set satisfying the infinitude and Bertrand interval properties can omit infinitely many complete square intervals. An explicit model would rule out any deduction from those properties alone. The essential open step for primes is to exclude large gaps with the precise crossing position in gap_criterion.

Publication decision: hold. Neither permitted terminal value for publication.json describes this result. The reduction can be checked locally, but the universal bound on consecutive primes still lacks a proof.

## Turn 2

Legendre's conjecture remains open here. BertrandObstruction.lean refutes the proposed implication from infinitude and Bertrand coverage to a member between every two consecutive squares. Its explicit set hits every (x,2x] for natural x≥1, and even (x,x+4⌊√x⌋+6] for x≥36. It misses (n²,(n+1)²) for every even n≥10. The proof covers the endpoints and all indices. The earlier gap_criterion still applies to actual consecutive primes.

The Lean results concern the comparison set. The checked claim and both harness templates still require Nat.Prime. At the first model failure n=10, the actual interval contains 101. The source and bounded prior work are documented in research.md. No admissible tactics candidate or terminal publication decision follows. GitHub readiness is on hold.

Next, use prime factorization to count the composite survivors of sieving by primes ≤n/2. For n≥10 only products of two primes can survive. Compare their exact count against the number of survivors. A uniform positive difference would prove the large-index case.

## Turn 3

For all n≥10 the number of primes in (n²,(n+1)²) equals the number of integers surviving the sieve by primes ≤n/2 minus an exact sum over primes n/2<p≤n. Each summand counts primes in the cofactor interval [⌊n²/p⌋+1,⌊((n+1)²−1)/p⌋]. SemiprimeSieve.lean proves existence and uniqueness of the factor pair for every surviving composite, and handles n=1,…,9 separately. The finite counting deduction and the row-width bound appear in sieve-reduction.md.

Each row contributes at most two. The row n=21,p=11 attains two. Using two for every row loses the required strict inequality at n=13, with six survivors and three rows. The exact correction there is only one. Next test the sharper cofactor count restricted to residues coprime to 30. To settle the target one must still prove the survivor count exceeds the correction for every n≥10, or verify an interval with equality for the exact correction.

Publication remains on hold. The fixed statement is about Nat.Prime at every positive index. The new identity is an elementary reduction, with no novelty claim. The bounded computation of Sorenson and Webster cited in research.md also leaves the unbounded range. The n=13 instance refutes only the sufficient estimate. There is no tactics candidate for either fixed template and neither allowed terminal publication decision is supported.

## Turn 4

The fixed Legendre claim remains open. WheelCorrection.lean gives an exact cofactor sieve for the turn 3 identity. Every eligible cofactor satisfies n<q≤2n+1. For n≥10 it is prime exactly when its least prime factor exceeds ⌊√(2n+1)⌋. Sieving only up to ⌊√n⌋ can misclassify composites at arbitrarily large n, even when supplemented by coprimality to any fixed positive modulus. A prime-square cofactor supplies the obstruction. These are statements about all eligible rows; the construction never gives an empty interval of actual primes.

In the finite experiment the survivor count exceeded the wheel-30 upper correction for all 10≤n≤2000. Its smallest surplus was 4 at n=11; its first overcount was 13·49 in the n=25 interval. The uniform strict surplus remains unproved. For publication the source, open endpoints and full quantifier agree with the earlier audit. Existing bounded work and the new reduction leave the universal positivity gap. No fixed-target tactics or terminal publication file are warranted.

Next test the gap criterion from turn 1 on blocks between successive record prime gaps. With a running maximum G, a violating gap starting at p requires 2⌊√p⌋+5≤G. Derive a global restriction on which record blocks and which initial portion of each block need checking, preserving the square position of the actual pair. This uses an independent gap condition after the limit of fixed cofactor tests has been proved.


## 04-beal · active

Model: `gpt-6.2-astra`  
Turns started: 7  
Workspace: [files](jobs/04-beal/)

Research route: 1/5 · rotations: 0 · last assessment: local_only

## Turn 1

The fixed Beal claim remains open in this job. Lean checked an equivalence between the exact imported claim and the absence of positive solutions with coprime summand bases and each exponent either 4 or an odd prime. The formal statement includes bases equal to 1. The written argument in research.md removes those using Mihăilescu's theorem, and proves pairwise coprimality on the equation. The source already reports the exponent reduction.

A separate written construction fixes two positive coprime bases greater than 1 and produces compatible roots at all powers of any prescribed finite set of primes, for each signature. The roots live in the corresponding p-adic rings. Their existence supplies no integer witness. Raising precision at a fixed prime set cannot settle the remaining universal exclusion by congruence infeasibility alone.

Next, use actual integer factorization when a common odd prime p divides the second and third exponents. With U=C^(z/p), V=B^(y/p), set D=U−V and Q=(U^p−V^p)/D. Derive the exact p-adic correction to extracting x-th powers from DQ=A^x and test the exceptional branch p | D before attempting descent. This move covers shared-exponent placements only. Reduced signatures with three distinct exponents still require a global argument.

No admissible counterexample or full tactics proof was found. There is no full-claim result ready for GitHub. The supplied checker still records that no target candidate was submitted. The separate reduction replay is documented in research.md.

## Turn 2

The shared-odd-prime frontier move is complete. For D=U−V and Q=(U^p−V^p)/D, Lean checked gcd(Q,D)=gcd(p,D) and v_p(Q)=1 when p divides D. If DQ is an x-th power in that branch, the exact factor shapes are D=p^(x−1)s^x and Q=p t^x. Both converse implications are written out. The ordinary example Q(543,116,3)=13^5 refutes the proposed shortcut via a prime of small multiplicity in Q. An example with Q=3·13^5 does the same for the corrected factor Q/3. See FactorReduction.lean and factor-check.txt.

A written reduction now covers every exponent placement, including pairwise distinct exponents. In the algebra with T^z=B^y over ℤ[1/(Bz)], (C−T) must be an x-th ideal power. Together with x dividing v_ℓ(C^z−B^y) at every prime ℓ dividing z this condition is also sufficient, assuming positive coprime B,C and positive difference. The dual-number test in factor-reduction.md explains why ramified primes cannot simply be left in the integral order.

The gap is to exclude simultaneous satisfaction of the ideal and scalar conditions. Next test the passage from an ideal x-th root to an element-power equation, retaining the exact x-torsion and unit obstructions; then specialize to mixed y,z where the binomial is irreducible. No target tactics candidate or admissible witness exists in this work. The source statement and target agree on positivity, strict exponent thresholds and a nontrivial common divisor. The exact claim remains open here, and publication as a solution is premature. The readiness validator accepts only settlement decisions, so its requested decision cannot truthfully be supplied this turn.

## Turn 3

For each B,x,z and r=y mod z there is now one finite list of norm-kernel classes δ, independent of both C and k=(y−r)/z. An admissible primitive difference is an x-th power exactly when C−B^k u=δg^x in the product of fields with u^z=B^r, subject to positivity and gcd(B,C)=1. The norm filter absorbs the earlier tests at primes dividing z. The proof in twist-descent.md retains nonprincipal ideal roots and all unit classes. No uniform exclusion of the resulting equations is known from this work.

For B=2,y=5,z=3,x=4 the norm filter leaves four ordinary-unit twists. Their roots are integral. Lean ruled out all four coefficient systems modulo 4, and direct polynomial convolution reproduced the result. A separate quadratic-ring argument excludes every primitive solution where one summand base is a power of two, the other summand exponent is even, and the right exponent is divisible by 3. The class-group reduction and quadratic extraction are written proofs. Lean checked coefficient identities, the modulo-4 exhaustion and the final modulo-8 contradiction.

For the distinct exponents (5,7,3), B=2, the five possible global unit twists are incompatible with the combination of moduli 31 and 25. At 31 only twist 3 and C≡27 survive. Twist 3 has no coefficient solution modulo 25. The same two tests exclude A^5+2^h=C^3 for all odd A,C and h≡7 modulo 15: dividing by a suitable fifth power of 2 is legitimate at both odd moduli. Replacing 5 and 3 by multiples is allowed by rebasing. The exact coefficient tests are computational and the transfer to the original branch is written. Next classify the other h modulo 15 with 3 not dividing h using the same field and a complete table of surviving twist indices. The case 3 dividing h uses a reducible algebra.

The source and fixed target both require arbitrary positive bases, all exponents above 2 and a common divisor greater than 1. Neither a proof of that universal statement nor an admissible counterexample is available. Full-claim publication is not ready. The readiness schema offers only settlement values; publication.json records the actual open status.

## Turn 4

For positive odd A,C in A^5+2^h=C³ with h>2, only h≡1 (mod 15) remains in this work. The independently replayed twist table excludes residues 2,4,7,8,11,13,14. The published primitive-solution exclusions of Poonen and Bruin handle h divisible by 5 and 3 respectively. The remaining twist passes every local test of solubility at a single place; an explicit signed seed works at odd primes, with primitive local points at 2 and positive real points. This obstruction extends to every odd x>2, z>2 and h=1+xzj for the same power-of-two summand.

The fixed-support reduction in support-reduction.md covers the entire target as S,x,z vary. For each fixed triple (finite prime support S and outer exponents x,z), the middle-base and middle-exponent quantifiers reduce to effectively finite S-integral point sets with an exact inverse. The global proof still lacks a uniform exclusion across those triples. The residue table is computational; the reductions, prior-theorem applications and local-solubility argument are written. No new statement in this turn was Lean kernel-checked.

Next test a global descent on v³=u^5+2 over the quintic field generated by a root of X^5+2. Determine the norm-one cube classes that u−β can represent, including primes over 2 and 5 and the exact dyadic denominator conditions. The final requirement is to rule out positive global points, even if the new covering curves are locally soluble. There is no verified full proof or admissible witness to submit or publish.

## Turn 5

The quintic descent is complete for the stated dyadic branch. The class group of ℚ(α), α⁵=2, is trivial, and two explicit units generate its units modulo cubes. The mod-9 test leaves only u+α=(α−1)g³ and forces u≡−1 mod 9. This class and the earlier cubic-field twist have compatible local points at every place, including the prescribed dyadic denominators and positive real coordinates. The construction extends to both outer exponents odd and h=1+xzj. The signed point is inadmissible globally.

For J, the Jacobian of v³=u⁵+2, two independent counts give orders 2493 at 7 and 16880 at 11. They force J(ℚ) to have trivial torsion. The divisor (−1,1)−∞ has infinite order, so rank zero is impossible. The effective point bound from turn 4 has not been exhausted. No certified rank upper bound or admissible global point was obtained. The written proof and exact computational evidence are in quintic-descent.md. No new Lean target tactics were submitted.

Next test a divisor-class descent over ℚ(ζ₃) for the endomorphism 1−ζ₃ of J. Determine the ambient Selmer classes and local images at primes over 2,3,5, and separate the rational Mordell–Weil rank bound from the dimension of the point-image set. A rank bound below 4 would meet the rank hypothesis for classical Chabauty. The fixed claim remains open; neither settlement verdict is supported for publication.

## Turn 6

The residual genus-4 Jacobian has rational rank 1 or 2. The full divisor-class descent gives the upper bound 2: four global unit dimensions and five local dimensions at 3 have a joint span of seven. The known infinite-order divisor gives the lower bound. The two-dimensional surviving evaluation space is generated by e=α−1 and f=1+α+α³, α⁵=2. The exact arithmetic was independently replayed, including the class-group relations and the local cube tests.

Using that bound, the 2-adic logarithms show that across all j≥1 there is at most one rational affine point with v₂(u)=−3j, v₂(v)=−5j on v³=u⁵+2. Even one would force rank 2. Thus at most one primitive positive A⁵+2^(1+15j)=C³ remains. A finite rational search found no point in its box. Existence or emptiness of the entire disk is unresolved.

Next test the global realization of f in the divisor quotient. If f fails to lift globally then the rank is 1 and the disk is empty. If an independent rational divisor representing f is found, compute its logarithm and test the now explicit span against the disk. Written mathematics and exact computational certificates are in rank-and-disk.md. There is no new complete Lean tactics candidate, no admissible witness and no full-claim result ready to publish.


