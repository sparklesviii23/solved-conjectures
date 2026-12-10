# SLO Error-Budget Burn Rate: Span / Event Start <= End Timestamp Ordering

**Proved for the AutoPrize model.** A finish time clamped to at least the start never precedes it, and subtracting then re-adding the start reconstructs that finish.

[Original specification](https://autoprize.org/challenges/r2-observability-slo-error-budget-span-time-ord) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5143) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
