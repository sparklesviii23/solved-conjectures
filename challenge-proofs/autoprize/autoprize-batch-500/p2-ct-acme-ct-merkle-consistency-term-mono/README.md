# CT Merkle Tree Consistency Proof: Monotonic Term / Epoch Advancement

**Proved for the AutoPrize model.** After two max-updates, the resulting term is no smaller than the starting term or the first update value.

[Original specification](https://autoprize.org/challenges/p2-ct-acme-ct-merkle-consistency-term-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10279) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
