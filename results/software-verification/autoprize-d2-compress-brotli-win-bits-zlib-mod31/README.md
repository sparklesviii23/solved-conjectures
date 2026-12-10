# Brotli Ring-Buffer Window <= 24-bit: zlib Header Checksum Modulo-31 Soundness

**Proved for the AutoPrize model.** Acceptance by the modeled two-field check implies that 31 divides 256c+f.

[Original specification](https://autoprize.org/challenges/d2-compress-brotli-win-bits-zlib-mod31) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4947) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
