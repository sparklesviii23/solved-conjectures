# Sliding Window Log Accuracy: Window Update Upper-Bound Overflow Guard

**Proved for the AutoPrize model.** A successful window increment strictly increases the previous window and does not exceed 1000.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-sliding-window-window-overflow) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4986) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
