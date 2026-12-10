# Flush eligibility monotonicity

**Proved for the AutoPrize model.** After a page becomes eligible at a flushed log position, it remains eligible when that position increases.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-2pc-prepare-wal-before-data) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3641) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Apply transitivity to the natural-number comparison defining eligibility.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
