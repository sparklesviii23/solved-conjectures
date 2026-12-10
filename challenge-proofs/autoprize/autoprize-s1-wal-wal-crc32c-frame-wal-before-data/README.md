# WAL Torn-Write CRC32C Framing: WAL-Before-Data Flush Invariant

**Proved for the AutoPrize model.** A permitted page flush stays permitted after increasing the flushed position.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-crc32c-frame-wal-before-data) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6808) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
