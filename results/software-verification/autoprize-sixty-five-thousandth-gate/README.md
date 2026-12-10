# The Sixty-Five-Thousandth Gate

**Proved for the AutoPrize model.** With lengths below 65536, equality of the modeled tag-times-65536-plus-length headers forces both tags and both lengths equal.

[Original challenge](https://autoprize.org/challenges/d1-codec-cbor-canonical-canonical-inj) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
