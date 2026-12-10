# Liveness Probe Failure Threshold: WAL-Before-Data Flush Invariant

**Proved for the AutoPrize model.** A page position covered by a flushed position remains covered after increasing the flushed position.

[Original specification](https://autoprize.org/challenges/r2-observability-health-live-budget-wal-before-data) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9964) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
