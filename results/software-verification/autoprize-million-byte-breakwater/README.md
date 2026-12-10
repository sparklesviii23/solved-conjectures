# The Million-Byte Breakwater

**Proved for the AutoPrize model.** From an initial size at most 1,048,576, adding a message cannot cross that cap; the same invariant holds for an arbitrary finite stream of message sizes.

[Original specification](https://autoprize.org/challenges/q1-msg-batch-size-cap-batch-byte-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4496) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Producer Batch Byte-Size Ceiling: Producer Batch Byte-Size Ceiling](https://autoprize.org/challenges/q1-msg-batch-size-cap-batch-byte-cap) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
