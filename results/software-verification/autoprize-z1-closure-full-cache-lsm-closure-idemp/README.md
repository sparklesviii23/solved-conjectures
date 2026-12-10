# Singleflight -> S3FIFO -> Bloom -> LSM: End-to-End Multi-Retry Exactly-Once Closure

**Proved for the AutoPrize model.** From an unset Boolean flag, any positive number of model retries increments the initial write counter exactly once.

[Original specification](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4659) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
