# Singleflight -> S3FIFO -> Bloom -> LSM: End-to-End Commit-to-Disk-and-Quorum Durability

**Proved for the AutoPrize model.** The acknowledgement predicate returns true only if the log position is at most the flush position and the quorum is at most the acknowledgement count.

[Original specification](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4658) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
