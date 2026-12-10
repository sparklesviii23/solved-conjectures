# The Audit Shadow

**Proved for the AutoPrize model.** Across any request stream, the audit count stays ahead of or equal to the mutation count.

[Original specification](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-audit) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4030) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Across any request stream, the audit count stays ahead of or equal to the mutation count. A stronger lemma preserves their exact difference.

[Original challenge title: Fencing -> Raft -> WAL -> FS Closure: End-to-End Complete Auditability Over Request Streams](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-audit) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
