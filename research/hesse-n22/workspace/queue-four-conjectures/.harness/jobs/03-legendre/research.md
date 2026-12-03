## Turn 1 — prediction before attempting the proof

For every consecutive pair of natural primes p < q, let s = Nat.sqrt p. The fixed claim is equivalent to requiring q < (s+2)^2 for every such pair. Success means proving both directions, including the first square interval and construction of a consecutive bounding pair from any missed interval. Replay with the Mathlib environment's enumerated Lean command recorded below once located.

Replay from the job directory (zsh), using the installed Lean 4.34.0-rc1 and matching Mathlib build:

    pkg='/Users/vii/Projects/harness/proof-harness/BNA crystals/lean/.lake/packages'
    libs=("$pkg"/*/.lake/build/lib/lean(N/))
    LEAN_PATH="${(j.:.)libs}" lean +leanprover/lean4:v4.34.0-rc1 GapReduction.lean

The supplied journal and frontier files were absent. The first route therefore audits quantifiers and endpoints. The catalogue URL could not be retrieved. The supplied problem, both templates and claim.lean agree with the positive-integer, open-interval statement in [Sorenson and Webster](https://doi.org/10.1007/s40993-024-00589-4). Their published computation verifies a bounded range. No novelty is claimed for the gap reformulation.

The supplied legendre_unbounded_intervals gives a successful index beyond every threshold. Its index depends on a chosen prime, whereas the fixed claim prescribes the index. The supplied legendre_fixed_offsets_fail precludes any uniform bounded prefix of offsets. Bertrand's upper bound of twice the lower endpoint exceeds the next square for n ≥ 3. None supplies the missing uniform estimate.

For the forward implication, apply the claim to floor(sqrt(p))+1. The resulting prime is larger than p, and thus at least its successor q. For the reverse implication, handle n=1 with 2. For n≥2 take the largest prime p at most n² and the least prime q greater than n². Maximality and minimality give consecutiveness. A prime cannot equal n², so floor(sqrt(p))≤n−1. The gap condition gives q<(n+1)². This also covers several successive missed intervals by detecting the first square interval skipped by the pair.

Endpoint stress test: writing s=floor(sqrt(p)), failure requires p≤(s+1)²−1 and q≥(s+2)²+1 because q is prime. Subtraction forces q−p≥2s+5. This is necessary for failure. The converse would discard the position of p relative to the next square. Evidence and complete scopes are in GapReduction.lean. The replay above checks both the equivalence and the necessary cutoff. No enumeration was used.

The unresolved step is excluding the crossing for actual consecutive primes in the remaining large-gap regime. A distinct next route is to test whether Bertrand-scale prime existence can by itself exclude crossings, using infinite model sets satisfying the same interval bounds. This would assess the inputs to a proposed proof, not primality of any witness to the original claim.

## Turn 2 — prediction before attempting the proof

There is a predicate S on natural numbers with a member in (x,2x] for every x≥1, yet with no member in (n²,(n+1)²) for every even n≥10. Test the stronger model consisting of primes up to 72 together with m²+2 for positive odd m. Success requires a Lean proof for both unbounded quantifiers. Infinitude then follows from the first property. Replay from the job directory in zsh:

    pkg='/Users/vii/Projects/harness/proof-harness/BNA crystals/lean/.lake/packages'
    libs=("$pkg"/*/.lake/build/lib/lean(N/))
    LEAN_PATH="${(j.:.)libs}" lean +leanprover/lean4:v4.34.0-rc1 BertrandObstruction.lean

The first unblocked frontier move was taken. The exact model is S = {primes at most 72} ∪ {(2k+1)²+2 | k≥0}. For 1≤x<36, Mathlib's Bertrand theorem supplies a prime at most 2x≤70. For x≥36 put s=⌊√x⌋ and let m be the odd integer in {s+1,s+2}. Then x<m²+2≤(s+2)²+2≤2x since s≥6. The same construction gives m²+2≤x+4s+6. Taking x arbitrarily large proves unboundedness. For every even n≥10 the finite prime prefix lies below n². Every odd m satisfies m≤n−1 or m≥n+1, so m²+2 lies outside (n²,(n+1)²). In particular the same S passes the global growth tests and fails infinitely many square tests.

Endpoint audit: x=1 is handled by 2, x=36 by the square-root construction. At n=10 the finite prefix ends below 100. The strict lower and inclusive upper bounds on (x,2x] agree with the Mathlib lemma. The comparison model is not the predicate in claim.lean. For instance 27=5²+2 belongs to S and is composite, while the actual prime 101 belongs to the first exhibited missed interval (100,121). Neither numeral is needed for the proof.

The failed assumption was that infinitude plus Bertrand coverage would alone imply the square property for a predicate. Even adding the eventual uniform additive bound 4⌊√x⌋+6 does not repair that inference. The obstruction applies to arguments using only these properties. It leaves open sharper constants, square-position information, and arguments using prime factorization. The evidence is BertrandObstruction.lean. The proof uses Mathlib's Nat.exists_prime_lt_and_le_two_mul for the finite prefix only. The square-root construction and its application to the comparison predicate are elementary; no priority claim is made.

Next prime-specific test: for n≥10, sieve the open interval by primes ≤n/2. Every surviving composite must have exactly two prime factors counted with multiplicity since three factors each greater than n/2 give a product larger than (n+1)². Attempt an exact count by ordered size p≤q with p>n/2, p≤n and n²<pq<(n+1)². A lower bound on survivors strictly exceeding this count would suffice. The uniform strict inequality remains to be established.

Verification: two fresh Lean processes exited 0 on the final file. bertrand-check.txt and bertrand-replay.txt agree byte for byte. The three declarations list only propext, Classical.choice and Quot.sound. There was no census or numerical experiment.

## Turn 3 — prediction before attempting the proof

For each n≥10, multiplication is a bijection from prime pairs n/2<p≤n, p≤q, n²<pq<(n+1)² onto the composite integers in that interval having no prime divisor ≤n/2. Success requires both directions, uniqueness, the resulting exact count identity and an audit of the omitted small indices. Replay the structural check with the turn 1 zsh command substituting SemiprimeSieve.lean for GapReduction.lean.

Stress test before search: does the convenient sufficient bound |R|>2·#{primes p in (n/2,n]} hold throughout 10≤n≤300? Find the first failure by direct integer trial division, then verify that single instance separately in Lean. Replay with python3 row_bound_test.py.

Result: SemiprimeSieve.lean proves the unique size-ordered factor pair characterization for each integer in the open interval at every n≥10. The least prime factor is the inverse first coordinate. A third factor would force m≥p³≥4p²≥(n+1)² since n+1≤2p and p≥6. In the converse direction the least factor of the product is p. All interval primes survive. Thus counting the disjoint rows gives the exact prime-count identity in sieve-reduction.md. This last counting deduction is written mathematics. The nine small indices are separately witnessed in Lean. The source's lower and upper strict inequalities, prime predicate and index quantifier are preserved.

Each cofactor row has diameter less than 4 and all prime cofactors are odd, giving at most two per row. The two entries 41,43 for n=21,p=11 show that replacing two by one fails even for a single row. However, the sufficient lower bound using two for every row fails already at n=13. row_bound_test.py tested successive n starting at 10, stopping at 13 within the specified limit 300, using trial division and exact enumeration of all 2n interior integers. It found six survivors and three eligible smaller primes at 13. The two exact sets are independently specified in crude_bound_obstruction, which uses Lean's decision procedure. This only rules out an all-index uniform strict inequality with the crude correction; it leaves open eventual estimates. The actual correction is one here. No finite census was used to infer the classification.

Next test an upper correction counting only the eligible cofactors coprime to 30 in each row. All prime cofactors exceed n≥10. This keeps easily computed row endpoints and excludes multiples of 2,3,5. Determine whether the resulting sufficient inequality also has an explicit obstruction before investing in uniform estimates. The classification alone gives no uniform lower bound on survivors.

Final verification: two separate Lean processes accepted all four declarations, with identical axiom reports in sieve-check.txt and sieve-replay.txt. For the n=13 sets, Lean used extensionality, interval cases and norm_num for least factors, plus decide for the three row primes. The finite discovery script and its cache played no role in the Lean proofs.

## Turn 4 — prediction before calculation

Test |R(n)|>W30(n) for 10≤n≤2000. W30 counts eligible row cofactors coprime to 30. Record the first failed strict inequality or the least surplus in the tested range, and the first overcount relative to the exact correction. Replay: python3 row_bound_test.py --wheel. In parallel with the finite test, attempt a uniform replacement: every eligible cofactor q satisfies n<q≤2n+1, so trial division of q by primes ≤⌊√(2n+1)⌋ should make the row correction exact for every n≥10. Success requires a universal proof and independent replay of decisive evidence.

The finite search used the earlier trial-division primality test, a segmented integer sieve of the 2n strict interior points, and floor endpoints for each cofactor row. It visited every integer n from 10 through 2000, inclusive. wheel-search.json records no failed inequality. The minimum surplus was 4, first attained at n=11. The first row overcount occurred at n=25, where p=13 and q=49 give 625<637<676, gcd(49,30)=1, and 49=7². There were three counted pairs and only two true semiprimes. This directly checks the overcount independent of the cache. At n=11 the survivors in (121,144) are 127,131,133,137,139,143. The two wheel pairs are (7,19) and (11,13). Neither finite observation proves a uniform surplus.

Uniform calculation: write Row(n,p,q) for a prime p with n/2<p≤n and n²<pq<(n+1)². These inequalities imply n<q≤2n+1. Indeed q≤n violates the lower product bound; q≥2(n+1) gives pq≥(n+1)² since 2p≥n+1. For n≥10 the cofactor is prime exactly when its least prime factor exceeds ⌊√(2n+1)⌋. A composite has a factor at most √q. A prime q equals its least factor and is greater than the cutoff. Combined with turn 3 this gives an exact correction using a common cofactor sieve of this depth at each n.

The cutoff cannot generally be replaced by ⌊√n⌋, even with a fixed coprimality check. Fix any modulus M≥1 and threshold B. Choose prime r≥B+M+10, set q=r², and choose a Bertrand prime q/2<p≤q. Set n=⌊√(pq)⌋. Then p≤n<2p. The product pq cannot be square: p>r, and if p divides the putative square root, cancellation forces p to divide r². Hence the strict endpoints of the row hold. The cofactor is composite, coprime to M, and its least factor r exceeds √n because n<q. Thus arbitrarily late rows pass both weaker tests. WheelCorrection.lean gives the exact quantifiers. The result concerns exact row counting. A strict whole-interval surplus could tolerate overcounts, and the construction does not refute that inequality.

The required comparison is still missing. Precisely, if E30 counts wheel-accepted pairs with composite q and P counts primes in the interval, then |R|−W30=P−E30 by the turn 3 bijection. No bound here proves P>E30. No novelty is claimed for trial division or Bertrand's theorem. The original catalogue attribution and the published finite verification by Sorenson and Webster are recorded above. The checked templates require actual primes, including strict endpoints, for every n≥1. The reduced tests, checked small cases and bounded search settle neither permitted terminal publication decision.

Lean replay: use the turn 1 zsh command with WheelCorrection.lean. Two independent Lean processes exited 0 and produced identical reports (wheel-check.txt and wheel-replay.txt), using only propext, Classical.choice and Quot.sound. The Python search supplies finite evidence only.
