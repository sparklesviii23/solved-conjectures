# Singleflight -> S3FIFO -> Bloom -> LSM: End-to-End Bounded Memory Across All Pipeline Buffers

**Proved for the AutoPrize model.** A sum of four natural buffer counts, each at most cap, is at most 4·cap.

[Original specification](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-mem) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4660) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
