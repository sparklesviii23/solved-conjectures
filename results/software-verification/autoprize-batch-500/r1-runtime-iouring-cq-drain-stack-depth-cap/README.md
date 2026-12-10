# io_uring CQ Completion Accounting: Verifier Stack / Call-Frame Depth Bound

**Proved for the AutoPrize model.** When capped addition of used and frame succeeds, its result is at least used and at most 4096.

[Original specification](https://autoprize.org/challenges/r1-runtime-iouring-cq-drain-stack-depth-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9736) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
