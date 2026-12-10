# IR Optimization Semantics Preservation: Deterministic Transition Confluence

**Proved for the AutoPrize model.** Equal initial states and inputs yield equal transition results given by modular addition, and the result is below the positive modulus. The catalogue specifies 64.

[Original specification](https://autoprize.org/challenges/m2-refine-verif-comp-pass-determ-exec) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8710) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. Accepted proof; 5 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
