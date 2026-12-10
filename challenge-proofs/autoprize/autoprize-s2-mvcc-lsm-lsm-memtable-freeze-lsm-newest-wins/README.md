# LSM Immutable MemTable Ordering: LSM Highest-SeqNo Version Dominance

**Proved for the AutoPrize model.** The timestamp returned by resolving two timestamp-value pairs is the maximum input timestamp.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-memtable-freeze-lsm-newest-wins) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6816) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
