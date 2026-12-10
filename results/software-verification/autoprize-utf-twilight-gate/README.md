# The UTF Twilight Gate

**Proved for the AutoPrize model.** Every code-point value below 128 is rejected by the modeled two-byte-width predicate.

[Original challenge](https://autoprize.org/challenges/d1-codec-utf8-overlong-overlong-rej) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
