# Forward Simulation Single-Step Commute: Wire Codec Decode(Encode(x)) Round-Trip

**Proved for the AutoPrize model.** For naturals a and b with b below the radix, dividing a times the radix plus b by the radix and taking the remainder recovers (a,b). The catalogue specifies 64.

[Original specification](https://autoprize.org/challenges/m2-refine-fwd-sim-step-codec-rt) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8215) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
