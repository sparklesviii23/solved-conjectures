# The Twin Chronicle

**Proved for the AutoPrize model.** For every finite Boolean request stream, the two counters increase by the same number of true entries, preserving any initial audit lead.

[Original challenge](https://autoprize.org/challenges/r3-e2e-comp-e2e-audit-chain-end-e2e-audit-completeness) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
