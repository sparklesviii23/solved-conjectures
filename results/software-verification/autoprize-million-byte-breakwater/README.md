# The Million-Byte Breakwater

**Proved for the AutoPrize model.** From an initial size at most 1,048,576, adding a message cannot cross that cap; the same invariant holds for an arbitrary finite stream of message sizes.

[Original challenge](https://autoprize.org/challenges/q1-msg-batch-size-cap-batch-byte-cap) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
