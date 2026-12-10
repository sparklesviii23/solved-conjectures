# Readiness -> GOAWAY -> WAL Fsync: Zero-Downtime Config & Key Reload Monotonicity

**Proved for the AutoPrize model.** Readiness -> GOAWAY -> WAL Fsync: Zero-Downtime Config & Key Reload Monotonicity

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-drain-zero-loss-e2e-reload-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=7175) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
