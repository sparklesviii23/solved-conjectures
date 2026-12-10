# The Centurial Lattice

**Proved for the AutoPrize model.** Rounding up to a 100-unit sector returns a multiple of 100 at least the requested size and less than 100 above it.

[Original specification](https://autoprize.org/challenges/r2-observability-shutdown-deadline-sector-align) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4515) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Shutdown Hard-Deadline Bound: Direct-IO Sector Alignment Divisibility](https://autoprize.org/challenges/r2-observability-shutdown-deadline-sector-align) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
