# SLO Error-Budget Auto-Rollback Trigger: Leader Lease Non-Overlap Exclusion

**Proved for the AutoPrize model.** If old expiry plus a nonnegative skew is strictly before a new start, old expiry is strictly before that start.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-slo-auto-rollbk-lease-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8772) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
