# Alertmanager Dedup Window Bound: Direct-IO Sector Alignment Divisibility

**Proved for the AutoPrize model.** Rounding size upward by the stated arithmetic formula with block size 60 gives a multiple of 60 no smaller than the original size.

[Original specification](https://autoprize.org/challenges/r2-observability-alert-dedup-win-sector-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5156) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
