# Serving generation lower bounds

**Proved for the AutoPrize model.** The generation selected for serving is at least the current and requested generations.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-backpress-full-e2e-reload-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3730) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The selection is their maximum.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
