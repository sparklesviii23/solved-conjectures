# WAL-Before-Data Flush Rule: WAL-Before-Data Flush Invariant

**Proved for the AutoPrize model.** Once a record position is at or below the durable position, advancing the durable position preserves eligibility.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-before-data-wal-before-data) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4710) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
