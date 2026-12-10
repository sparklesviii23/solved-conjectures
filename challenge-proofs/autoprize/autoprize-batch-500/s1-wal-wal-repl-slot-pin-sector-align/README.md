# Replication Slot WAL Retention: Direct-IO Sector Alignment Divisibility

**Proved for the AutoPrize model.** Rounding a natural size up to alignment 16 never decreases it and produces a multiple of 16.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-repl-slot-pin-sector-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9434) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
