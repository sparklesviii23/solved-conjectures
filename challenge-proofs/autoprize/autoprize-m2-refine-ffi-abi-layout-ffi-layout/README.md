# C/Rust FFI Struct Offset & Size Match: FFI Struct Field Offset Non-Overlap

**Proved for the AutoPrize model.** Rounding the first field size up to an eight-byte boundary yields a multiple of eight at least as large as the original size; the second bound compares identical expressions.

[Original specification](https://autoprize.org/challenges/m2-refine-ffi-abi-layout-ffi-layout) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4679) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
