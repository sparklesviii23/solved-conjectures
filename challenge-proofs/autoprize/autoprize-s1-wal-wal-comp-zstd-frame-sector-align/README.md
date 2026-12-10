# Compressed WAL Frame Integrity: Direct-IO Sector Alignment Divisibility

**Proved for the AutoPrize model.** Rounding a natural-number length up by the stated formula yields a multiple of 64 no smaller than the input.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-comp-zstd-frame-sector-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4711) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
