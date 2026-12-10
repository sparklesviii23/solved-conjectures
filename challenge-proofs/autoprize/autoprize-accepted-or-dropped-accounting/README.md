# Accepted-or-dropped accounting

**Proved for the AutoPrize model.** Each modeled event increments the sum of the accepted and dropped counters by one.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-2pc-prepare-card-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3733) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Split on the Boolean outcome and verify both updates.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
