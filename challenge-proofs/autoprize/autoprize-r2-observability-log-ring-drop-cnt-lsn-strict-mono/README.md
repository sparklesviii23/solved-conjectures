# Async Log Ring Drop Accounting: WAL LSN / Generation Strict Monotonicity

**Proved for the AutoPrize model.** Appending two positive record lengths strictly advances the natural-number position at each of the two appends.

[Original specification](https://autoprize.org/challenges/r2-observability-log-ring-drop-cnt-lsn-strict-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5139) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
