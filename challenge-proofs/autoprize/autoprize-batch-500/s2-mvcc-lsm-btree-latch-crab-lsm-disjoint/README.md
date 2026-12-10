# B+-Tree Latch-Crabbing Deadlock Free: LSM SSTable Key-Range Disjointness

**Proved for the AutoPrize model.** If the first upper endpoint is below the second lower endpoint, no natural key in the first interval can belong to the second.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-btree-latch-crab-lsm-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9491) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
