# Epoch-Based Reclamation Safety: Epoch-Based Reclamation Safe Free Horizon

**Proved for the AutoPrize model.** A successful epoch test implies that the retire epoch precedes the minimum reader epoch (the test demands at least 3 epochs of separation).

[Original specification](https://autoprize.org/challenges/r1-runtime-ebr-grace-period-ebr-grace) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5044) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
