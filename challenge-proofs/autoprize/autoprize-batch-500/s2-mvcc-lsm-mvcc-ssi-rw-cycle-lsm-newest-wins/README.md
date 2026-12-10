# SSI rw-Antidependency Cycle Guard: LSM Highest-SeqNo Version Dominance

**Proved for the AutoPrize model.** The version resolver returns a pair whose first coordinate equals the maximum of the two supplied sequence numbers.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-mvcc-ssi-rw-cycle-lsm-newest-wins) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9657) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
