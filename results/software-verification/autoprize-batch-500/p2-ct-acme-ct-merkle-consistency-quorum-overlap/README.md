# CT Merkle Tree Consistency Proof: Strict Majority Quorum Intersection

**Proved for the AutoPrize model.** For two counts in [q,n] with 2q > n, their sum exceeds n. This statement concerns cardinalities, not identities or sets.

[Original specification](https://autoprize.org/challenges/p2-ct-acme-ct-merkle-consistency-quorum-overlap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10457) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
