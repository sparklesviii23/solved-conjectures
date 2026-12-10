# Chaos Fault-Injection Safety Invariant: Cell-Based Blast Radius Fraction Bound

**Proved for the AutoPrize model.** Removing one from a positive natural count and restoring one gives the initial count.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-chaos-fault-safe-cell-blast-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6633) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
