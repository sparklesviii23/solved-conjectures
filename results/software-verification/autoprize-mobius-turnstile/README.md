# The Möbius Turnstile

**Proved for the AutoPrize model.** A push preserves head–tail ordering and capacity for a valid ring; occupancy advances by one or saturates at 4096.

[Original challenge](https://autoprize.org/challenges/r1-runtime-slab-align-disjoint-ring-non-overwrite) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
