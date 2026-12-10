# LZ4 Literal/Match Offset Bounds: LZ77 Back-Reference Distance Within History

**Proved for the AutoPrize model.** An accepted distance is positive and at most the output length; subtracting it yields a strictly earlier position.

[Original specification](https://autoprize.org/challenges/d2-compress-lz4-block-bounds-lz77-dist) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4943) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
