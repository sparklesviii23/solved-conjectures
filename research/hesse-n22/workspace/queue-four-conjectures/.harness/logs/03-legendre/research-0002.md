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
