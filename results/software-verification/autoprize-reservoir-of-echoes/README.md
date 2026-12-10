# The Reservoir of Echoes

**Proved for the AutoPrize model.** In the modeled flush, emitted bytes plus buffered bytes remain exactly constant for every flush budget.

[Original specification](https://autoprize.org/challenges/d2-compress-stream-flush-eof-flush-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4492) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Streaming Codec Flush Completeness: Streaming Flush Byte Conservation](https://autoprize.org/challenges/d2-compress-stream-flush-eof-flush-conserve) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
