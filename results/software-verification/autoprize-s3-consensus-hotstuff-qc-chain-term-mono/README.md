# HotStuff 3-Chain QC Safety: Monotonic Term / Epoch Advancement

**Proved for the AutoPrize model.** After two max updates the resulting term is no smaller than either the initial term or the first incoming term.

[Original specification](https://autoprize.org/challenges/s3-consensus-hotstuff-qc-chain-term-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4687) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
