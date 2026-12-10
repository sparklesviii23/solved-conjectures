# Async Task Stack Guard Bounds: Epoch-Based Reclamation Safe Free Horizon

**Proved for the AutoPrize model.** If the retirement epoch plus the positive margin 4096 is no greater than the minimum reader epoch, the retirement epoch is strictly smaller.

[Original specification](https://autoprize.org/challenges/r1-runtime-stack-canary-guard-ebr-grace) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9901) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
