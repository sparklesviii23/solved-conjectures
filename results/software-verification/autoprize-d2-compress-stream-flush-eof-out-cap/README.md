# Streaming Codec Flush Completeness: Streaming Output Buffer Hard Ceiling

**Proved for the AutoPrize model.** Folding a list of nonnegative increments, accepting each only if the total remains within the cap, preserves the initial cap bound.

[Original specification](https://autoprize.org/challenges/d2-compress-stream-flush-eof-out-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4953) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
