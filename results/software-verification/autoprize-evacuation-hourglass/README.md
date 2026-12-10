# The Evacuation Hourglass

**Proved for the AutoPrize model.** Starting with n in-flight operations, n drain steps leave zero; the auxiliary theorem gives the remainder for any step budget.

[Original challenge](https://autoprize.org/challenges/o2-ha-fail-region-drain-0-region-drain) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
