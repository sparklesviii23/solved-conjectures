# Backward Simulation Safety Preservation: WASM / Interpreter Fuel Termination Bound

**Proved for the AutoPrize model.** If one model step returns remaining fuel rather than none, the returned natural number is strictly less than the initial fuel.

[Original specification](https://autoprize.org/challenges/m2-refine-bwd-sim-safety-wasm-fuel) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8716) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
