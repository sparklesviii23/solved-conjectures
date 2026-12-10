# The Möbius Turnstile

**Proved for the AutoPrize model.** A push preserves head–tail ordering and capacity for a valid ring; occupancy advances by one or saturates at 4096.

[Original specification](https://autoprize.org/challenges/r1-runtime-slab-align-disjoint-ring-non-overwrite) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4514) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Slab Allocator Alignment/Disjoint: Ring Buffer Producer-Consumer Non-Overwrite](https://autoprize.org/challenges/r1-runtime-slab-align-disjoint-ring-non-overwrite) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
