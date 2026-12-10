# ELOOP Symlink Traversal Depth Cap: Page-Cache Flush Clears All Dirty Pages

**Proved for the AutoPrize model.** For every natural number n of dirty pages, the model's sequence of n flush steps leaves zero dirty pages.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-symlink-depth-dirty-wb-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9415) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. Accepted proof; 5 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
