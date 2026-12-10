# The Quartet Loom

**Proved for the AutoPrize model.** The padded Base64 length formula is divisible by four and is at least the input byte count.

[Original challenge](https://autoprize.org/challenges/d1-codec-b64-canon-pad-b64-len-mult4) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
