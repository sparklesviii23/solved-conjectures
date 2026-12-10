# Singleflight -> S3FIFO -> Bloom -> LSM: Zero-Loss Graceful Shutdown Closure

**Proved for the AutoPrize model.** The model shutdown sets ready false and in-flight count zero, and leaves committed no greater than flushed.

[Original specification](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4662) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
