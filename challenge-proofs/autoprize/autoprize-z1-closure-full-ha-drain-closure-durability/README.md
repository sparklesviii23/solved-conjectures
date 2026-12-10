# PDB -> Readiness -> GOAWAY -> Fsync: End-to-End Commit-to-Disk-and-Quorum Durability

**Proved for the AutoPrize model.** A Boolean acknowledgement guard being true implies both the flush and quorum inequalities used to define it.

[Original specification](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6609) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
