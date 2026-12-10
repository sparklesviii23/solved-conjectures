# Wire Codec Decode(Encode(x)) = Some x: Vertical Refinement Transitivity

**Proved for the AutoPrize model.** Given two relations on naturals that each imply ordinary order, a chain of the two relations implies ordinary order between its endpoints.

[Original specification](https://autoprize.org/challenges/m2-refine-codec-roundtrip-ref-trans) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8703) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. Accepted proof; 5 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
