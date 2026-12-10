# The UTF Twilight Gate

**Proved for the AutoPrize model.** Every code-point value below 128 is rejected by the modeled two-byte-width predicate.

[Original specification](https://autoprize.org/challenges/d1-codec-utf8-overlong-overlong-rej) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4489) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: UTF-8 Overlong Sequence Rejection: Overlong Encoding Minimal-Width Enforcement](https://autoprize.org/challenges/d1-codec-utf8-overlong-overlong-rej) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
