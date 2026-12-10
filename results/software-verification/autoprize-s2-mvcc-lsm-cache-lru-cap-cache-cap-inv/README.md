# LRU Cache Capacity Conservation: Cache Eviction Capacity Invariant

**Proved for the AutoPrize model.** Starting at most 1024, any finite sequence of capped insertions and saturating decrements remains at most 1024.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-cache-lru-cap-cache-cap-inv) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4718) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
