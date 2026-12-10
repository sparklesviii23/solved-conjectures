# Multi-Step Trace Inclusion Impl <= Spec: Crash-Recovery Refinement Idempotence

**Proved for the AutoPrize model.** The map (d,m) ↦ (d,d) is idempotent on natural-number pairs.

[Original specification](https://autoprize.org/challenges/m2-refine-fwd-sim-star-crash-rec-sim) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=7088) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
