# The Cumulative Weir

**Proved for the AutoPrize model.** Folding any finite sequence of chunk sizes through the modeled bounded emitter preserves the output cap.

[Original specification](https://autoprize.org/challenges/d2-compress-zip-out-budget-out-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4495) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Streaming Output-Buffer Hard Ceiling: Streaming Output Buffer Hard Ceiling](https://autoprize.org/challenges/d2-compress-zip-out-budget-out-cap) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
