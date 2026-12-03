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
