# The Quartet Loom

**Proved for the AutoPrize model.** The padded Base64 length formula is divisible by four and is at least the input byte count.

[Original specification](https://autoprize.org/challenges/d1-codec-b64-canon-pad-b64-len-mult4) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4493) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Base64 / Base64URL Canonical Padding: Base64 Encoded Output Multiple-of-4 Length](https://autoprize.org/challenges/d1-codec-b64-canon-pad-b64-len-mult4) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
