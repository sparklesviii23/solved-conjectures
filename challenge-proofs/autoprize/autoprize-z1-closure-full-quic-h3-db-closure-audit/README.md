# eBPF -> QUIC -> HTTP/3 -> MVCC Closure: End-to-End Complete Auditability Over Request Streams

**Proved for the AutoPrize model.** The request fold preserves muts ≤ audits by incrementing both counters together or leaving both unchanged.

[Original specification](https://autoprize.org/challenges/z1-closure-full-quic-h3-db-closure-audit) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6591) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
