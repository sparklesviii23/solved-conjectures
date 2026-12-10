# Multi-Paxos Ballot Monotonicity: CRDT Join-Semilattice Associativity & Idempotence

**Proved for the AutoPrize model.** The merge defined as natural-number maximum is associative and idempotent.

[Original specification](https://autoprize.org/challenges/s3-consensus-paxos-ballot-mono-crdt-assoc) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4686) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
