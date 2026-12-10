# WAL -> Raft Quorum -> MVCC Read: Graceful Drain + WAL Fsync Zero-Loss Composition

**Proved for the AutoPrize model.** The shutdown transition sets the in-flight count to zero and sets the flushed count to at least the committed count.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-wal-raft-mvcc-e2e-drain-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5151) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
