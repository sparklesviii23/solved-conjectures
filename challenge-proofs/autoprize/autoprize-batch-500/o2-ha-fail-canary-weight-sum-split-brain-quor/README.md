# Blue/Green Canary Weight Conservation: Multi-Region Strict-Majority Split-Brain Guard

**Proved for the AutoPrize model.** Two counts summing to at most n cannot each be strictly larger than half of n.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-canary-weight-sum-split-brain-quor) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9017) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
