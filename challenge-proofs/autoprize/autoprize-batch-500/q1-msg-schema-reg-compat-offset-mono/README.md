# Schema Registry Backward Compatibility: Partition Offset Strict Monotonicity

**Proved for the AutoPrize model.** Starting at offset off, the k-step increment recursion ends at off+k.

[Original specification](https://autoprize.org/challenges/q1-msg-schema-reg-compat-offset-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9001) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
