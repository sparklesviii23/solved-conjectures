# Snapshot visibility

**Proved for the AutoPrize model.** A version visible in the half-open timestamp interval remains visible at a later timestamp strictly before its upper endpoint.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-mvcc-vis-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3558) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The lower-bound condition persists by transitivity, and the later timestamp is assumed below the upper endpoint. The modeled rule is interval membership, not a database or filter implementation.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
