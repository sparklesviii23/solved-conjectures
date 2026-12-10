# The Last Ballot

**Proved for the AutoPrize model.** The modeled two-phase commit decision returns false if the yes-vote count is strictly below the total.

[Original challenge](https://autoprize.org/challenges/s3-consensus-2pc-atomic-commit-2pc-unanimous) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
