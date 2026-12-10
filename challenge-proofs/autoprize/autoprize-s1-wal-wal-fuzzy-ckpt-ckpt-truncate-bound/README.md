# Fuzzy Checkpoint RecLSN Bound: Checkpoint Truncation Safety Horizon

**Proved for the AutoPrize model.** The minimum of the two supplied positions is at most each position.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-fuzzy-ckpt-ckpt-truncate-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4713) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
