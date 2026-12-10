# Cell-Based Architecture Blast Radius: Cross-Region Replication Lag RPO Bound

**Proved for the AutoPrize model.** If the truncated-difference lag test passes, the primary index is at most the replica index plus the allowed lag.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-cell-blast-rad-rpo-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9013) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
