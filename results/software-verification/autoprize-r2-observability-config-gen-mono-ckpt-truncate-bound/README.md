# Hot-Reload Config Generation Mono: Checkpoint Truncation Safety Horizon

**Proved for the AutoPrize model.** Taking the minimum of the two log positions produces a truncation boundary no larger than either.

[Original specification](https://autoprize.org/challenges/r2-observability-config-gen-mono-ckpt-truncate-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5140) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
