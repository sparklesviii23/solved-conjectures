# Atomic RefCount Zero-Drop Safety: Ring Buffer Producer-Consumer Non-Overwrite

**Proved for the AutoPrize model.** Conditional tail increment preserves head ≤ tail and tail − head ≤ 1024 when both held initially.

[Original specification](https://autoprize.org/challenges/r1-runtime-refcount-zero-free-ring-non-overwrite) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10037) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
