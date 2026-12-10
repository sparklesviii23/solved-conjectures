# The Reservoir of Echoes

**Proved for the AutoPrize model.** In the modeled flush, emitted bytes plus buffered bytes remain exactly constant for every flush budget.

[Original challenge](https://autoprize.org/challenges/d2-compress-stream-flush-eof-flush-conserve) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
