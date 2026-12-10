# Histogram monotonicity

**Proved for the AutoPrize model.** Folding nonnegative increments into a natural counter never decreases its initial value.

[Original specification](https://autoprize.org/challenges/r2-observability-hdr-hist-mono-counter-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3303) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Induction generalizes the accumulator and uses transitivity at each addition.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. This establishes only the theorem in that specification, not a property of a production implementation. The solution was developed with AI assistance and submitted as `sparklesviii23`.
