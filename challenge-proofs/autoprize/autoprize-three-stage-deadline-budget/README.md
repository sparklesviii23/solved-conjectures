# Three-stage deadline budget

**Proved for the AutoPrize model.** The remaining budget after three modeled stages never exceeds the initial budget.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-backpress-full-e2e-deadline-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3727) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Unfold the three subtractions and use natural-number arithmetic.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
