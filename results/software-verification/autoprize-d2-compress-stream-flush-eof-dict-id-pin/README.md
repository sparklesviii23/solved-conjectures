# Streaming Codec Flush Completeness: Dictionary ID Exact Pinning Check

**Proved for the AutoPrize model.** Unequal modeled dictionary identifiers fail the exact-match check.

[Original specification](https://autoprize.org/challenges/d2-compress-stream-flush-eof-dict-id-pin) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4948) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
