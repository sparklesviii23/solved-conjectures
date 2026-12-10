# Shard Rebalance Quorum Preservation: Pod Disruption Budget Min-Available Guard

**Proved for the AutoPrize model.** If the eviction boolean permits removal, the minimum available count is at most the ready count minus one.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-shard-rebal-quor-pdb-min-avail) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8972) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
