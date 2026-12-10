# The Last-Reference Lock

**Proved for the AutoPrize model.** Decrementing a reference counter larger than one never sets the free flag and subtracts exactly one.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-cow-refcnt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4035) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Decrementing a reference counter larger than one never sets the free flag and subtracts exactly one.

[Original challenge title: POSIX Atomic rename+fsync Durability: CoW / Inode Refcount Free-Only-At-Zero](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-cow-refcnt) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
