# Raft Current-Term Commit Rule: Quorum Distinct-Operator Diversity Floor

**Proved for the AutoPrize model.** Meeting the count threshold 3 implies that the count plus one exceeds 3.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-curr-term-com-sct-diversity) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8776) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
