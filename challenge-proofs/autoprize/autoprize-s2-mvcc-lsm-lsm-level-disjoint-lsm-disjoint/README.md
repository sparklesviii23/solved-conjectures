# LSM L1+ SSTable Disjoint Ranges: LSM SSTable Key-Range Disjointness

**Proved for the AutoPrize model.** Two closed key intervals cannot share a key when the first ends strictly before the second starts.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-level-disjoint-lsm-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4916) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
