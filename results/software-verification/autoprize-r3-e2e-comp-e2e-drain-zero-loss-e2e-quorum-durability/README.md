# Readiness -> GOAWAY -> WAL Fsync: End-to-End Write Quorum + Read Quorum Linearizability

**Proved for the AutoPrize model.** If write and read quorum sizes have a sum greater than n, their sum minus n is positive; this statement is purely numeric.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-drain-zero-loss-e2e-quorum-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5153) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
