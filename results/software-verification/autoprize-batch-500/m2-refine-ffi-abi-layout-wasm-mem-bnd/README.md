# C/Rust FFI Struct Offset & Size Match: WASM Linear Memory Page Bounds

**Proved for the AutoPrize model.** A true Boolean range check bounds both the starting address and the starting address plus length by the model page capacity, 65,536 times the page count.

[Original specification](https://autoprize.org/challenges/m2-refine-ffi-abi-layout-wasm-mem-bnd) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8707) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. Accepted proof; 5 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
