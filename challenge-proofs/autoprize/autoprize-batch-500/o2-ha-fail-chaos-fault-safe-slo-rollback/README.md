# Chaos Fault-Injection Safety Invariant: SLO Error-Budget Automatic Rollback Gate

**Proved for the AutoPrize model.** The arithmetic rollback predicate is true when the error count is strictly greater than the budget.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-chaos-fault-safe-slo-rollback) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9000) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
