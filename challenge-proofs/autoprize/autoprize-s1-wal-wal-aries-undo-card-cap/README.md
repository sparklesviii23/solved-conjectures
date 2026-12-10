# ARIES CLR Undo Idempotence: Bounded Cardinality / Ring Drop Accounting

**Proved for the AutoPrize model.** Processing one Boolean event increases accepted plus dropped by exactly one.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-aries-undo-card-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4709) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
