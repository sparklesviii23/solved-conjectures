# FFI (ptr, len) Non-Null & Cap Bound: Wire Codec Decode(Encode(x)) Round-Trip

**Proved for the AutoPrize model.** For radix B and b < B, dividing a*B+b by B with remainder returns the pair (a,b).

[Original specification](https://autoprize.org/challenges/m2-refine-ffi-slice-len-codec-rt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6860) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
