# The Refinement Relay

**Proved for the AutoPrize model.** Two arbitrary relations whose edges respect numeric order still respect order when composed.

[Original specification](https://autoprize.org/challenges/m2-refine-bisim-equiv-ref-trans) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4034) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Two arbitrary relations whose edges respect numeric order still respect order when composed.

[Original challenge title: Protocol State-Machine Bisimulation: Vertical Refinement Transitivity](https://autoprize.org/challenges/m2-refine-bisim-equiv-ref-trans) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
