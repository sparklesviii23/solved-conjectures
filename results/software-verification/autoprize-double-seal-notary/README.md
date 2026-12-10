# The Double-Seal Notary

**Proved for the AutoPrize model.** A successful acknowledgement test implies that the log position is covered by the flush and the acknowledgement count meets quorum. These conditions are also sufficient.

[Original specification](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4462) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Fencing -> Raft -> WAL -> FS Closure: End-to-End Commit-to-Disk-and-Quorum Durability](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-durability) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
