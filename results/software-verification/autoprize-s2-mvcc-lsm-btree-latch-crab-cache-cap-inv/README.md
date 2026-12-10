# B+-Tree Latch-Crabbing Deadlock Free: Cache Eviction Capacity Invariant

**Proved for the AutoPrize model.** Starting at most 64, any finite sequence of capped insertions and saturating decrements remains at most 64.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-btree-latch-crab-cache-cap-inv) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4931) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
