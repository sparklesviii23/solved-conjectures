# The Atlas Frame

**Proved for the AutoPrize model.** A successful frame reservation advances usage by exactly the frame size while staying at or below 4096.

[Original specification](https://autoprize.org/challenges/r1-runtime-slab-align-disjoint-stack-depth-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4516) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Slab Allocator Alignment/Disjoint: Verifier Stack / Call-Frame Depth Bound](https://autoprize.org/challenges/r1-runtime-slab-align-disjoint-stack-depth-cap) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
