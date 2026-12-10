# Disjoint memory slots

**Proved for the AutoPrize model.** Distinct indices yield disjoint 16-byte slots in the arena model.

[Original specification](https://autoprize.org/challenges/r1-runtime-arena-bump-bounds-slab-align-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3366) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

If i < j, then i + 1 ≤ j. Multiplication by 16 gives the half-open interval boundary.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
