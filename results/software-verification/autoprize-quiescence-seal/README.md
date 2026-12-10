# The Quiescence Seal

**Proved for the AutoPrize model.** Shutdown sets the in-flight count to zero and the flushed position to at least the committed position; applying shutdown twice yields the same full record.

[Original challenge](https://autoprize.org/challenges/r3-e2e-comp-e2e-drain-zero-loss-e2e-drain-durability) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
