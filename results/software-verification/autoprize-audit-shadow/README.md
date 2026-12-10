# The Audit Shadow

**Proved for the AutoPrize model.** Across any request stream, the audit count stays ahead of or equal to the mutation count. A stronger lemma preserves their exact difference.

[Original challenge](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-audit) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
