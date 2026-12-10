# DR Failover Data-Loss Zero Bound: SLO Error-Budget Automatic Rollback Gate

**Proved for the AutoPrize model.** When the natural-number error count exceeds the budget, the Boolean rollback test returns true.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-dr-drill-rpo-slo-rollback) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4691) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
