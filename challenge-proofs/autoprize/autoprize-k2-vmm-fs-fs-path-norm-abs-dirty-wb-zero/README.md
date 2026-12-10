# Canonical Realpath Prefix Containment: Page-Cache Flush Clears All Dirty Pages

**Proved for the AutoPrize model.** Exactly n unit decrements flush a natural-number count initialized to n to zero.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-path-norm-abs-dirty-wb-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6841) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
