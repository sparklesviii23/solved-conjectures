# Trace -> Metrics -> PII -> AuditChain: End-to-End Complete Auditability Over Request Streams

**Proved for the AutoPrize model.** Folding over any finite request stream preserves the inequality from mutation count to audit count, because a mutation increments both.

[Original specification](https://autoprize.org/challenges/z1-closure-full-obs-audit-closure-audit) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4673) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
