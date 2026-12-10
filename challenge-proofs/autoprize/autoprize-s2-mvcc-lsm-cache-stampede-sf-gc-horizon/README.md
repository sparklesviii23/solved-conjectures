# Singleflight Cache-Stampede Guard: Vacuum / GC Safe Horizon Preservation

**Proved for the AutoPrize model.** Eligibility at the oldest snapshot implies the ending timestamp is no later than any active snapshot.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-cache-stampede-sf-gc-horizon) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6813) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
