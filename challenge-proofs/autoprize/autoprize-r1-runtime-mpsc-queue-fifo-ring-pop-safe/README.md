# MPSC Intrusive Queue Ordering: Ring Buffer Consumer Non-Underflow

**Proved for the AutoPrize model.** If head ≤ tail, advancing the head only when head < tail leaves it between its old value and the tail.

[Original specification](https://autoprize.org/challenges/r1-runtime-mpsc-queue-fifo-ring-pop-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5054) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
