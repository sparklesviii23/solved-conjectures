# Wire Codec Decode(Encode(x)) = Some x: Multi-Step Trace Inclusion Impl <= Spec

**Proved for the AutoPrize model.** For all step counts n, repeatedly incrementing the first coordinate commutes with the map taking the sum of coordinates.

[Original specification](https://autoprize.org/challenges/m2-refine-codec-roundtrip-fwd-sim-star) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6873) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
