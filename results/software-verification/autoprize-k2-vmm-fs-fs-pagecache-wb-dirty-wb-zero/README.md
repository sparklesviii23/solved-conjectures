# Page Cache Dirty-Bit Writeback Order: Page-Cache Flush Clears All Dirty Pages

**Proved for the AutoPrize model.** With n dirty pages initially, n decrementing flush steps leave zero dirty pages.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-pagecache-wb-dirty-wb-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4935) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
