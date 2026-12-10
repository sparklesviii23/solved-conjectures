# The Codex Signet

**Proved for the AutoPrize model.** The modeled dictionary-ID gate rejects every unequal pair of identifiers.

[Original specification](https://autoprize.org/challenges/d2-compress-zstd-dict-id-dict-id-pin) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4494) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: zstd Dictionary ID Exact Pinning: Dictionary ID Exact Pinning Check](https://autoprize.org/challenges/d2-compress-zstd-dict-id-dict-id-pin) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
