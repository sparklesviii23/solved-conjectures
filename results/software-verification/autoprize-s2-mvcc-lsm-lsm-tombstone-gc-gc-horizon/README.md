# LSM Tombstone Bottom-Level GC: Vacuum / GC Safe Horizon Preservation

**Proved for the AutoPrize model.** A version end bounded by the oldest snapshot is also bounded by any later active snapshot.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-tombstone-gc-gc-horizon) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4919) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
