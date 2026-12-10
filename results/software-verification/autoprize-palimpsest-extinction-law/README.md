# The Palimpsest Extinction Law

**Proved for the AutoPrize model.** Flushing n dirty pages for n steps leaves zero. In fact k flush steps leave the starting count minus k, truncated at zero.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-dir-fsync-dirty-wb-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4479) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Parent Directory fsync Ordering: Page-Cache Flush Clears All Dirty Pages](https://autoprize.org/challenges/k2-vmm-fs-fs-dir-fsync-dirty-wb-zero) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
