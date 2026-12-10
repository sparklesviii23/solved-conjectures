# HTTP/2 Window -> Sem -> io_uring: End-to-End Backpressure Memory Ceiling

**Proved for the AutoPrize model.** The sum of three nonnegative queue sizes, each no greater than cap, is no greater than three times cap.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-backpress-full-e2e-backpress) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5148) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
