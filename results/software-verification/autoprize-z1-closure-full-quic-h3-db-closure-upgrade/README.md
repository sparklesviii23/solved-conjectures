# eBPF -> QUIC -> HTTP/3 -> MVCC Closure: Zero-Downtime Rolling Upgrade Monotonicity

**Proved for the AutoPrize model.** A true Boolean upgrade guard implies old generation ≤ new generation and required availability ≤ actual availability.

[Original specification](https://autoprize.org/challenges/z1-closure-full-quic-h3-db-closure-upgrade) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6594) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
