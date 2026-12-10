# Metric Label Cardinality Cap: Bounded Cardinality / Ring Drop Accounting

**Proved for the AutoPrize model.** Recording one boolean outcome increases the sum of accepted and dropped counts by exactly one.

[Original specification](https://autoprize.org/challenges/r2-observability-prom-label-card-card-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5138) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
