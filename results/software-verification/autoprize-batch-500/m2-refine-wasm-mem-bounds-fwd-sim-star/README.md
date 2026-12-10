# WASM Linear Memory Page Bounds Check: Multi-Step Trace Inclusion Impl <= Spec

**Proved for the AutoPrize model.** For any number of steps, incrementing the first coordinate that many times and then summing equals incrementing the initial sum the same number of times.

[Original specification](https://autoprize.org/challenges/m2-refine-wasm-mem-bounds-fwd-sim-star) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8214) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
