# Raft InstallSnapshot Term/Index: Strict Majority Quorum Intersection

**Proved for the AutoPrize model.** If twice the quorum exceeds n, any two counts each at least that quorum and at most n sum to more than n.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-snap-install-quorum-overlap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8782) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
