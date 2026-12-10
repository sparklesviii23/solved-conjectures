# Checkpoint truncation bound

**Proved for the AutoPrize model.** The modeled safe truncation position exceeds neither input bound.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-2pc-prepare-ckpt-truncate-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3732) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The safe position is the minimum of the two bounds.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
