# The Hourglass Ratchet

**Proved for the AutoPrize model.** A delay at most 3,600 does not decrease when doubled and capped at 3,600, and cannot pass that ceiling.

[Original challenge](https://autoprize.org/challenges/q1-msg-wh-backoff-cap-backoff-cap) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
