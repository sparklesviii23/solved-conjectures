# Brotli Meta-Block Length Conservation: Canonical Huffman Kraft Sum Bound

**Proved for the AutoPrize model.** When the bounded weight accumulator accepts a new weight, its returned sum is between the old sum and the budget.

[Original specification](https://autoprize.org/challenges/d2-compress-brotli-metablk-huff-kraft) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4961) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
