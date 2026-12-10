# The Ouroboros Ledger

**Proved for the AutoPrize model.** Starting from any length, k modeled appends increase the length by exactly k.

[Original specification](https://autoprize.org/challenges/r2-observability-w3c-tracestate-cap-audit-chain-len) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4510) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: W3C tracestate 32-Member Cap: Tamper-Evident Audit Chain Index Continuity](https://autoprize.org/challenges/r2-observability-w3c-tracestate-cap-audit-chain-len) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
