# The Joinstone of Concord

**Proved for the AutoPrize model.** The scalar max operation used by the modeled counter is associative and idempotent.

[Original specification](https://autoprize.org/challenges/s3-consensus-crdt-gcounter-join-crdt-assoc) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4470) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: G-Counter CRDT Join-Semilattice: CRDT Join-Semilattice Associativity & Idempotence](https://autoprize.org/challenges/s3-consensus-crdt-gcounter-join-crdt-assoc) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
