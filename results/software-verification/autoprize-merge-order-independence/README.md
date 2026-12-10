# Merge order independence

**Proved for the AutoPrize model.** The numerical merge operation max is associative and idempotent.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-commit-mono-crdt-assoc) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3368) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Apply the associativity and idempotence laws for maximum on natural numbers. These are algebraic laws, not verification of Raft.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
