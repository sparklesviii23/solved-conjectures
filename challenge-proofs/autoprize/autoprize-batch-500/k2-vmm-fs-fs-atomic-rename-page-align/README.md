# POSIX Atomic rename+fsync Durability: Page / Sector Alignment Exact Divisibility

**Proved for the AutoPrize model.** Rounding a natural address up to alignment 4096 never decreases it and produces a multiple of 4096.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-page-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9697) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
