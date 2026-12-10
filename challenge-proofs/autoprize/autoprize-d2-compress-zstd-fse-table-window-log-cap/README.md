# zstd FSE Accuracy Log Bound: Decoder Sliding Window Memory Cap

**Proved for the AutoPrize model.** Clamping w to 12 ensures the modeled window size 2^min(w,12) is at most 2^12.

[Original specification](https://autoprize.org/challenges/d2-compress-zstd-fse-table-window-log-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4956) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
