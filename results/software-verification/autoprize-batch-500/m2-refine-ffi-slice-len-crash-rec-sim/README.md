# FFI (ptr, len) Non-Null & Cap Bound: Crash-Recovery Refinement Idempotence

**Proved for the AutoPrize model.** Copying the disk counter to both coordinates twice gives the same pair as copying it once.

[Original specification](https://autoprize.org/challenges/m2-refine-ffi-slice-len-crash-rec-sim) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8236) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
