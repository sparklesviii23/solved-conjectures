# The Watermark Astrolabe

**Proved for the AutoPrize model.** Given a watermark no greater than the end of the log, its update neither retreats nor passes the end.

[Original challenge](https://autoprize.org/challenges/q1-msg-kafka-hwm-bound-hwm-le-leo) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
