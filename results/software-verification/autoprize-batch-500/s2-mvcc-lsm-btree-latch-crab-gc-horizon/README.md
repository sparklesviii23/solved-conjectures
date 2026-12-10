# B+-Tree Latch-Crabbing Deadlock Free: Vacuum / GC Safe Horizon Preservation

**Proved for the AutoPrize model.** If a version end is eligible for collection against the oldest snapshot, it is no larger than any active snapshot at least that old in numerical value.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-btree-latch-crab-gc-horizon) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9407) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
