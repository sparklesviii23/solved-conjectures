# eBPF -> QUIC -> HTTP/3 -> MVCC Closure: Vertical Multi-Layer Refinement Composition

**Proved for the AutoPrize model.** The composition of three maps on natural numbers, each no greater than its input, is also no greater than its input.

[Original specification](https://autoprize.org/challenges/z1-closure-full-quic-h3-db-closure-refine) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8550) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
