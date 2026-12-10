# The Labyrinth Budget

**Proved for the AutoPrize model.** An arbitrary stream of proposed traversal costs respects the budget. Accepted costs add to the state; rejected costs leave it unchanged.

[Original challenge](https://autoprize.org/challenges/d1-codec-cbor-indef-close-cost-budget) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
