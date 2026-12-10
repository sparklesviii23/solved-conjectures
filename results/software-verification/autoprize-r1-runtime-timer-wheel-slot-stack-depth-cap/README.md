# Hashed Timer Wheel Slot Bounds: Verifier Stack / Call-Frame Depth Bound

**Proved for the AutoPrize model.** Whenever frame allocation succeeds, the new usage is between the previous usage and the capacity 4096, inclusively.

[Original specification](https://autoprize.org/challenges/r1-runtime-timer-wheel-slot-stack-depth-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5155) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
