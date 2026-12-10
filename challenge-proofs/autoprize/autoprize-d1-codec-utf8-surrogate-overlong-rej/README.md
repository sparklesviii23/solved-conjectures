# UTF-8 UTF-16 Surrogate Rejection: Overlong Encoding Minimal-Width Enforcement

**Proved for the AutoPrize model.** The modeled two-byte-width check rejects every natural code point below 128.

[Original specification](https://autoprize.org/challenges/d1-codec-utf8-surrogate-overlong-rej) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4957) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
