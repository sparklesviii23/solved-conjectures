# Raft Current-Term Commit Rule: CRDT Join-Semilattice Associativity & Idempotence

**Proved for the AutoPrize model.** Natural-number maximum is associative and idempotent.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-curr-term-com-crdt-assoc) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8984) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
