# Inode Hard-Link Count Conservation: CoW / Inode Refcount Free-Only-At-Zero

**Proved for the AutoPrize model.** From a reference count greater than one, decrementing returns false for freeing and leaves exactly one fewer reference.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-inode-nlink-cow-refcnt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4941) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
