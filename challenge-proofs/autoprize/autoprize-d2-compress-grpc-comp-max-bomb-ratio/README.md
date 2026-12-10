# gRPC Max Receive Message After Decomp: Decompression Bomb Expansion-Ratio Ceiling

**Proved for the AutoPrize model.** The modeled expansion-ratio test only accepts lengths with decompressed size at most 4194304 times compressed size.

[Original specification](https://autoprize.org/challenges/d2-compress-grpc-comp-max-bomb-ratio) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4950) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
