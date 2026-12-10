# Cell-Based Architecture Blast Radius: Autoscaler Replica Min/Max Bounds

**Proved for the AutoPrize model.** For ordered bounds lo and hi, clamping the desired count yields a value between lo and hi.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-cell-blast-rad-autoscale-clamp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8980) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
