# Per-Key Partition FIFO Order Guarantee: Producer Batch Byte-Size Ceiling

**Proved for the AutoPrize model.** The guarded addition of a message size cannot take an initially bounded batch above its cap.

[Original specification](https://autoprize.org/challenges/q1-msg-fifo-key-order-batch-byte-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6629) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
