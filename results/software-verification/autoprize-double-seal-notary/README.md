# The Double-Seal Notary

**Proved for the AutoPrize model.** A successful acknowledgement test implies that the log position is covered by the flush and the acknowledgement count meets quorum. These conditions are also sufficient.

[Original challenge](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-durability) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
