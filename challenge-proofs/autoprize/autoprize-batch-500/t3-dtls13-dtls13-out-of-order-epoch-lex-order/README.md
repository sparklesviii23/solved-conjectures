# DTLS 1.3 Out-of-Order Reassembly: Epoch-Sequence Lexicographic Ordering

**Proved for the AutoPrize model.** An earlier epoch paired with a sequence below the radix 65 has a smaller natural key than any later epoch.

[Original specification](https://autoprize.org/challenges/t3-dtls13-dtls13-out-of-order-epoch-lex-order) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10240) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
