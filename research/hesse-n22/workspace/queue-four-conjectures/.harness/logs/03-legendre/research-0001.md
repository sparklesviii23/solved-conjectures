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
