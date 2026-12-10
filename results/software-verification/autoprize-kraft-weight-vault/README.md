# The Kraft Weight Vault

**Proved for the AutoPrize model.** A successful addition to the model’s Kraft-weight accumulator never decreases it or exceeds its ceiling.

[Original specification](https://autoprize.org/challenges/d2-compress-deflate-huff-kraft-huff-kraft) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4491) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: DEFLATE Huffman Kraft Inequality: Canonical Huffman Kraft Sum Bound](https://autoprize.org/challenges/d2-compress-deflate-huff-kraft-huff-kraft) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
