# The Vanishing Page Cache

**Proved for the AutoPrize model.** The flush counter after k steps is exactly the initial dirty count minus k, truncated at zero.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-dirty-wb-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4029) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The flush counter after k steps is exactly the initial dirty count minus k, truncated at zero.

[Original challenge title: POSIX Atomic rename+fsync Durability: Page-Cache Flush Clears All Dirty Pages](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-dirty-wb-zero) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
