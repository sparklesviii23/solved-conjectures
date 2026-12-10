# Page Cache Dirty-Bit Writeback Order: Directory/Journal fsync Durability Barrier

**Proved for the AutoPrize model.** Publish eligibility at a durable position is preserved when the durable position increases.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-pagecache-wb-fsync-order) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9464) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
