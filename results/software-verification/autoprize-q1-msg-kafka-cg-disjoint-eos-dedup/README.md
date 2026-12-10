# Consumer Group Partition Disjointness: Exactly-Once Delivery Via Idempotent Dedup

**Proved for the AutoPrize model.** Two calls with the second using the first returned flag increment the applied counter exactly once.

[Original specification](https://autoprize.org/challenges/q1-msg-kafka-cg-disjoint-eos-dedup) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6632) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
