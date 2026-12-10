# The Quiescence Seal

**Proved for the AutoPrize model.** Shutdown sets the in-flight count to zero and the flushed position to at least the committed position; applying shutdown twice yields the same full record.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-drain-zero-loss-e2e-drain-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4508) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Readiness -> GOAWAY -> WAL Fsync: Graceful Drain + WAL Fsync Zero-Loss Composition](https://autoprize.org/challenges/r3-e2e-comp-e2e-drain-zero-loss-e2e-drain-durability) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
