# Sector alignment

**Proved for the AutoPrize model.** Rounding a natural size up to a multiple of 512 never decreases it and gives remainder zero modulo 512.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-direct-io-aln-sector-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3302) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Use division and remainder by the fixed modulus 512.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. This establishes only the theorem in that specification, not a property of a production implementation. The solution was developed with AI assistance and submitted as `sparklesviii23`.
