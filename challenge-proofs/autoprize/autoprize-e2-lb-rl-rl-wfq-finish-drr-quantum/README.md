# Weighted Fair Queuing Virtual Time: Deficit Round-Robin Quantum Fairness Bound

**Proved for the AutoPrize model.** After adding quantum 64 and serving an affordable packet, the resulting deficit is at most the initial deficit plus 64.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-wfq-finish-drr-quantum) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4981) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
