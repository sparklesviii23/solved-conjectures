# Shutdown Hard-Deadline Bound: Crash Replay / Idempotent Convergence

**Proved for the AutoPrize model.** Replacing a current position by its maximum with a record position twice gives the same result as doing it once.

[Original specification](https://autoprize.org/challenges/r2-observability-shutdown-deadline-replay-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5145) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
