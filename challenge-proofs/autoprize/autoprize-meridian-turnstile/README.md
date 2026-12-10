# The Meridian Turnstile

**Proved for the AutoPrize model.** A successful upgrade test implies a nondecreasing generation and availability at least the required minimum.

[Original specification](https://autoprize.org/challenges/z1-closure-full-rate-fair-closure-upgrade) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4458) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: XDP -> TokenBucket -> DRR -> Sem: Zero-Downtime Rolling Upgrade Monotonicity](https://autoprize.org/challenges/z1-closure-full-rate-fair-closure-upgrade) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
