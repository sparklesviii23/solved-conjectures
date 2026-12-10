# Brotli Meta-Block Length Conservation: Streaming Flush Byte Conservation

**Proved for the AutoPrize model.** Moving the smaller of the flush request and buffered bytes from buffered to emitted preserves their sum.

[Original specification](https://autoprize.org/challenges/d2-compress-brotli-metablk-flush-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4958) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
