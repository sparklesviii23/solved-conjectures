# Wire Codec Decode(Encode(x)) = Some x: FFI Struct Field Offset Non-Overlap

**Proved for the AutoPrize model.** At unit alignment the second offset equals the first size, so it lies after the first field; the stated end bound and alignment also hold.

[Original specification](https://autoprize.org/challenges/m2-refine-codec-roundtrip-ffi-layout) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8545) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
