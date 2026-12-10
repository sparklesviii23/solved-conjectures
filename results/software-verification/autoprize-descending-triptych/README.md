# The Descending Triptych

**Proved for the AutoPrize model.** Composing any three natural-number functions which individually never increase their input cannot increase the starting number.

[Original specification](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-refine) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4463) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Singleflight -> S3FIFO -> Bloom -> LSM: Vertical Multi-Layer Refinement Composition](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-refine) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
