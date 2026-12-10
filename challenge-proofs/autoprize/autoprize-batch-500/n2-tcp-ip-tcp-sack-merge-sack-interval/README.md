# TCP SACK Scoreboard Interval Merge: SACK / ACK Interval Merge Containment

**Proved for the AutoPrize model.** Every natural in either of two closed intervals belongs to the interval from their minimum left endpoint to their maximum right endpoint.

[Original specification](https://autoprize.org/challenges/n2-tcp-ip-tcp-sack-merge-sack-interval) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10197) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
