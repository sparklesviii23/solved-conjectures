# MVCC Snapshot Visibility Predicate: MVCC Snapshot Visibility Monotonicity

**Proved for the AutoPrize model.** If a first snapshot is in a half-open visibility interval, then a later snapshot still below its upper endpoint is also visible.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-mvcc-vis-pred-mvcc-vis-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4917) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
