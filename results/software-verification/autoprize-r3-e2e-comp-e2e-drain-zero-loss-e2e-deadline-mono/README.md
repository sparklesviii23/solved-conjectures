# Readiness -> GOAWAY -> WAL Fsync: End-to-End Compositional Deadline Conservation

**Proved for the AutoPrize model.** The natural-number budget remaining after three saturating subtractions is no greater than the original budget.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-drain-zero-loss-e2e-deadline-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5152) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
