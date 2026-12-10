# The Procrustean Crown

**Proved for the AutoPrize model.** Clamping a desired replica count into ordered bounds returns a count inside those bounds.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-autoscale-hyst-autoscale-clamp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4474) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Autoscaler Min/Max Replica Bounds: Autoscaler Replica Min/Max Bounds](https://autoprize.org/challenges/o2-ha-fail-autoscale-hyst-autoscale-clamp) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
