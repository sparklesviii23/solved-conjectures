# ELOOP Symlink Traversal Depth Cap: CoW / Inode Refcount Free-Only-At-Zero

**Proved for the AutoPrize model.** When a reference count exceeds one, decrementing it returns a false free flag and a natural count whose successor is the original.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-symlink-depth-cow-refcnt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9421) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. Accepted proof; 5 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
