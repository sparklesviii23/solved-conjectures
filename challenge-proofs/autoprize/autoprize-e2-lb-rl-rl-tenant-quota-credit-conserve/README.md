# Multi-Tenant Fair Quota Isolation: Flow-Control Credit Conservation Law

**Proved for the AutoPrize model.** Sending up to n remaining credits leaves the sum of sent and remaining credits unchanged.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-tenant-quota-credit-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4987) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
