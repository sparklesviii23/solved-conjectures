# Audit append length

**Proved for the AutoPrize model.** Appending k entries in the model returns the initial length plus k.

[Original specification](https://autoprize.org/challenges/r2-observability-health-ready-latch-audit-chain-len) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3745) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Induct on the append count, generalizing the starting length.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
