# The Fourfold Alignment Prism

**Proved for the AutoPrize model.** A successful modeled VTable check implies four-byte alignment and enough table space for the entire four-byte slot.

[Original specification](https://autoprize.org/challenges/d1-codec-flatbuf-vtable-vtable-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4490) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: FlatBuffers VTable Offset Bounds: Zero-Copy VTable Field Offset Bounds](https://autoprize.org/challenges/d1-codec-flatbuf-vtable-vtable-align) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
