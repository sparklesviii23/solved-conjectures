# Distributed Span Parent DAG: Tamper-Evident Audit Chain Index Continuity

**Proved for the AutoPrize model.** After k unit appends to a natural-number length, its final value equals the original length plus k.

[Original specification](https://autoprize.org/challenges/r2-observability-span-dag-acyclic-audit-chain-len) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5144) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
