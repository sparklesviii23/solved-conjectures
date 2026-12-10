# Canonical Realpath Prefix Containment: CoW / Inode Refcount Free-Only-At-Zero

**Proved for the AutoPrize model.** At count greater than one the free flag stays false and the reference count drops by exactly one.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-path-norm-abs-cow-refcnt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6852) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
