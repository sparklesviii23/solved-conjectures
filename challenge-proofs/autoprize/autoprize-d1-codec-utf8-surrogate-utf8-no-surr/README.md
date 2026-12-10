# UTF-8 UTF-16 Surrogate Rejection: UTF-16 Surrogate Range Exclusion

**Proved for the AutoPrize model.** Every natural code point in the inclusive surrogate range 55296–57343 fails the modeled scalar-value check.

[Original specification](https://autoprize.org/challenges/d1-codec-utf8-surrogate-utf8-no-surr) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4946) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
