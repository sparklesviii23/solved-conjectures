# The Last Ballot

**Proved for the AutoPrize model.** The modeled two-phase commit decision returns false if the yes-vote count is strictly below the total.

[Original specification](https://autoprize.org/challenges/s3-consensus-2pc-atomic-commit-2pc-unanimous) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4476) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Two-Phase Commit Atomicity: Two-Phase Commit Unanimous Vote Requirement](https://autoprize.org/challenges/s3-consensus-2pc-atomic-commit-2pc-unanimous) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
