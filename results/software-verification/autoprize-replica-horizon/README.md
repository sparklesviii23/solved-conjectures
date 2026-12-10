# The Replica Horizon

**Proved for the AutoPrize model.** The write gate accepts exactly when the primary position is at most the replica position plus allowed lag.

[Original challenge](https://autoprize.org/challenges/o2-ha-fail-active-active-cr-rpo-bound) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
