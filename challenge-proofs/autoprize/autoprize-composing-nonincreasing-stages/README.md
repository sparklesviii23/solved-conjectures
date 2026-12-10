# Composing nonincreasing stages

**Proved for the AutoPrize model.** A composition of three maps that never increase their inputs also never increases its input.

[Original specification](https://autoprize.org/challenges/z1-closure-full-msg-eos-closure-refine) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3650) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Apply each pointwise bound in sequence and use transitivity.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
