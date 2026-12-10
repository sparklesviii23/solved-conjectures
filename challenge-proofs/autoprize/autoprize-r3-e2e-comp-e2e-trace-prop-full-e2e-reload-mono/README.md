# W3C Trace -> Proxy -> gRPC -> DB: Zero-Downtime Config & Key Reload Monotonicity

**Proved for the AutoPrize model.** The served generation, defined to be the larger of the active and requested generations, is at least each input.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-trace-prop-full-e2e-reload-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5149) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
