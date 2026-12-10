# Wire Codec Decode(Encode(x)) = Some x: Wire Codec Decode(Encode(x)) Round-Trip

**Proved for the AutoPrize model.** Packing a pair into radix 256 and decoding by quotient and remainder recovers both inputs if the low digit is below 256.

[Original specification](https://autoprize.org/challenges/m2-refine-codec-roundtrip-codec-rt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4674) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
