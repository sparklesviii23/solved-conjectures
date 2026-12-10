# G-Counter CRDT Join-Semilattice: Monotonic Term / Epoch Advancement

**Proved for the AutoPrize model.** Two successive maximum updates bound both the starting term and the first proposed term.

[Original specification](https://autoprize.org/challenges/s3-consensus-crdt-gcounter-join-term-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6797) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
