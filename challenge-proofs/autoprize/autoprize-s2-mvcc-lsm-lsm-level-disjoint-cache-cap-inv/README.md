# LSM L1+ SSTable Disjoint Ranges: Cache Eviction Capacity Invariant

**Proved for the AutoPrize model.** Folding arbitrary insert/delete indicators preserves a stated upper capacity bound.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-level-disjoint-cache-cap-inv) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6811) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
