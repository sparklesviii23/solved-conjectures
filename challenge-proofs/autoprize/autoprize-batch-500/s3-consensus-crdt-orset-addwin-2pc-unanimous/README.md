# OR-Set CRDT Add-Wins Semantics: Two-Phase Commit Unanimous Vote Requirement

**Proved for the AutoPrize model.** When the yes count is less than the total, the equality-and-positive-total vote test returns false.

[Original specification](https://autoprize.org/challenges/s3-consensus-crdt-orset-addwin-2pc-unanimous) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9239) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
