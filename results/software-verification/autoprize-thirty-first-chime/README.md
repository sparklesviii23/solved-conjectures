# The Thirty-First Chime

**Proved for the AutoPrize model.** If the modeled zlib header check accepts, 31 divides the combined natural-number header value 256c+f.

[Original specification](https://autoprize.org/challenges/d2-compress-zlib-adler32-zlib-mod31) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4497) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: zlib RFC 1950 CMF/FLG Checksum Mod 31: zlib Header Checksum Modulo-31 Soundness](https://autoprize.org/challenges/d2-compress-zlib-adler32-zlib-mod31) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
