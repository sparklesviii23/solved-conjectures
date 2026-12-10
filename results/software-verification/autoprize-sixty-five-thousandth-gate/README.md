# The Sixty-Five-Thousandth Gate

**Proved for the AutoPrize model.** With lengths below 65536, equality of the modeled tag-times-65536-plus-length headers forces both tags and both lengths equal.

[Original specification](https://autoprize.org/challenges/d1-codec-cbor-canonical-canonical-inj) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4487) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: CBOR RFC 8949 Deterministic Encoding: Canonical Serializer Pair Injectivity](https://autoprize.org/challenges/d1-codec-cbor-canonical-canonical-inj) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
