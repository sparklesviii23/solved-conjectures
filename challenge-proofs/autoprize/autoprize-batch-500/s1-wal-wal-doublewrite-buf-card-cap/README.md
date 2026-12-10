# Doublewrite Buffer Torn-Page Fix: Bounded Cardinality / Ring Drop Accounting

**Proved for the AutoPrize model.** For either Boolean outcome, one record update increases accepted plus dropped by exactly one.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-doublewrite-buf-card-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9695) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
