# The Doppelgänger’s Ledger

**Proved for the AutoPrize model.** For a count greater than one, decrement leaves the free flag false and subtracts exactly one. The flag is proved equivalent to having at most one reference before the step.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-dir-fsync-cow-refcnt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4480) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Parent Directory fsync Ordering: CoW / Inode Refcount Free-Only-At-Zero](https://autoprize.org/challenges/k2-vmm-fs-fs-dir-fsync-cow-refcnt) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
