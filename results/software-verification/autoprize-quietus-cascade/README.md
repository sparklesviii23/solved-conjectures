# The Quietus Cascade

**Proved for the AutoPrize model.** After k drain steps from n active requests, exactly n minus k remain, truncated at zero.

[Original challenge](https://autoprize.org/challenges/r2-observability-feature-flag-buck-drain-to-zero) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
