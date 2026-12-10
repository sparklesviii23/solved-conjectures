# Total Terminating Parser Refinement: FFI Struct Field Offset Non-Overlap

**Proved for the AutoPrize model.** At unit alignment the second offset equals the first size, so it lies after the first field; the stated end bound and alignment also hold.

[Original specification](https://autoprize.org/challenges/m2-refine-parser-total-ffi-layout) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8211) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
