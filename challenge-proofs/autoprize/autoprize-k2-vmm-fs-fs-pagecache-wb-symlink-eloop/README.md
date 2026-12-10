# Page Cache Dirty-Bit Writeback Order: Symlink Traversal ELOOP Termination Bound

**Proved for the AutoPrize model.** A successful successor step increases depth without crossing its specified bound.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-pagecache-wb-symlink-eloop) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6832) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
