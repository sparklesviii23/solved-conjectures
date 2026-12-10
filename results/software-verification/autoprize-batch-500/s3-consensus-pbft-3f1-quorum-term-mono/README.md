# PBFT 3f+1 Byzantine Quorum: Monotonic Term / Epoch Advancement

**Proved for the AutoPrize model.** After two successive max updates, the result is at least the initial term and at least the first proposed term.

[Original specification](https://autoprize.org/challenges/s3-consensus-pbft-3f1-quorum-term-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8995) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
