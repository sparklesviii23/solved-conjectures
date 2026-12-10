# LSM Manifest Atomic Version Edit: Cache Eviction Capacity Invariant

**Proved for the AutoPrize model.** From any initial size at most 1024, every list of capped insertion or saturating removal updates ends at size at most 1024.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-manifest-ver-cache-cap-inv) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9687) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
