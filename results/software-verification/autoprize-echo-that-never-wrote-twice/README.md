# The Echo That Never Wrote Twice

**Proved for the AutoPrize model.** From an unseen state the first delivery adds one, and a repeat does not add another. More generally, each post-delivery state is fixed by delivery.

[Original challenge](https://autoprize.org/challenges/q1-msg-eos-idemp-dedup-eos-dedup) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
