# The Forty-Gate Catacomb

**Proved for the AutoPrize model.** Every successful single follow strictly increases depth and lands at most at 40. The proof also characterizes exactly which next depth can succeed.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-symlink-eloop) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4477) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: POSIX Atomic rename+fsync Durability: Symlink Traversal ELOOP Termination Bound](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-symlink-eloop) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
