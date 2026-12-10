# Block Device 512B Sector Alignment: Page / Sector Alignment Exact Divisibility

**Proved for the AutoPrize model.** Rounding a natural-number length up by the stated formula yields a multiple of 4096 no smaller than the input.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-direct-sector-page-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4933) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
