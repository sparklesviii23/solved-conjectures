# Slab Allocator Alignment/Disjoint: Ring Buffer Consumer Non-Underflow

**Proved for the AutoPrize model.** A conditional increment of the reader head cannot move it backward or past the tail, provided head ≤ tail initially.

[Original specification](https://autoprize.org/challenges/r1-runtime-slab-align-disjoint-ring-pop-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9889) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
