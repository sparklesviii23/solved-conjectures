# The Fourfold Alignment Prism

**Proved for the AutoPrize model.** A successful modeled VTable check implies four-byte alignment and enough table space for the entire four-byte slot.

[Original challenge](https://autoprize.org/challenges/d1-codec-flatbuf-vtable-vtable-align) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
