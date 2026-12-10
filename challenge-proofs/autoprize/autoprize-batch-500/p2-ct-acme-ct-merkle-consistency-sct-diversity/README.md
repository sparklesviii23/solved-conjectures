# CT Merkle Tree Consistency Proof: Quorum Distinct-Operator Diversity Floor

**Proved for the AutoPrize model.** Passing the natural count threshold 4 implies the count plus one is strictly greater than that threshold.

[Original specification](https://autoprize.org/challenges/p2-ct-acme-ct-merkle-consistency-sct-diversity) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10283) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
