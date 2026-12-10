# Metric Label Cardinality Cap: Graceful Shutdown In-Flight Request Drain

**Proved for the AutoPrize model.** Starting with n active requests, n calls to the unit-saturating drain leave zero active.

[Original specification](https://autoprize.org/challenges/r2-observability-prom-label-card-drain-to-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5146) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
