# Multi-Region Quorum Split-Brain Guard: Region Evacuation In-Flight Drain To Zero

**Proved for the AutoPrize model.** Starting with n units, n applications of saturated decrement leave zero units.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-split-brain-quor-region-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8981) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
