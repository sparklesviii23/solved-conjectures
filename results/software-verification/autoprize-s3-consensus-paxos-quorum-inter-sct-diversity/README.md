# Single-Decree Paxos Quorum Overlap: Quorum Distinct-Operator Diversity Floor

**Proved for the AutoPrize model.** A natural-number count passing the stated threshold has successor strictly above that threshold.

[Original specification](https://autoprize.org/challenges/s3-consensus-paxos-quorum-inter-sct-diversity) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6798) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
