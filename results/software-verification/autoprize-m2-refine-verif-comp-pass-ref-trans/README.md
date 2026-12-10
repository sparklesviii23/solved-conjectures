# IR Optimization Semantics Preservation: Vertical Refinement Transitivity

**Proved for the AutoPrize model.** Two binary relations which each imply natural-number order compose to imply natural-number order.

[Original specification](https://autoprize.org/challenges/m2-refine-verif-comp-pass-ref-trans) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=7076) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
