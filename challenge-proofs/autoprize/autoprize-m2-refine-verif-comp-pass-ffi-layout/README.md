# IR Optimization Semantics Preservation: FFI Struct Field Offset Non-Overlap

**Proved for the AutoPrize model.** The one-byte aligned offset is at least the first field size, its remainder modulo 1 is zero, and the displayed end offset bounds itself.

[Original specification](https://autoprize.org/challenges/m2-refine-verif-comp-pass-ffi-layout) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6866) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
