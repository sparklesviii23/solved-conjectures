# CT Merkle Tree Consistency Proof: Two-Phase Commit Unanimous Vote Requirement

**Proved for the AutoPrize model.** The unanimity Boolean is false whenever the count of yes votes is less than the total.

[Original specification](https://autoprize.org/challenges/p2-ct-acme-ct-merkle-consistency-2pc-unanimous) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10198) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
