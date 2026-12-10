# The Varint Decathlon

**Proved for the AutoPrize model.** A successful step of the modeled varint byte counter increases it by one without exceeding ten.

[Original specification](https://autoprize.org/challenges/d1-codec-proto-varint-10b-varint-max10) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4488) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Protobuf Varint <= 10-Byte Bound: Varint 64-Bit Byte-Count Ceiling](https://autoprize.org/challenges/d1-codec-proto-varint-10b-varint-max10) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
