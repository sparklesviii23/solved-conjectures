# AMQP/NATS Prefetch Credit Conservation: Consumer Group Partition Ownership Disjointness

**Proved for the AutoPrize model.** The canonical partition owner is a remainder strictly less than the positive owner count, not a proof of scheduler disjointness.

[Original specification](https://autoprize.org/challenges/q1-msg-mq-credit-flow-cg-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6628) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
