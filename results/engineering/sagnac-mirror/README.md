# Sagnac Mirror Ambiguity

**Original question.** Can a known bias reversal recover signed rotation and calibration in the scalar Sagnac model, and is recovery noise stable?

**Research thread:** [Research thread #33](https://github.com/sparklesviii23/solved-conjectures/issues/33).

A known bias reversal identifies signed rotation, backscatter and calibration in the scalar Adler phase model with unknown gain and offset. Under compact priors with a strict reversal margin and positive visibility, a fixed finite time grid gives an inverse whose error is linear in bounded readout noise.

[Paper (PDF)](paper.pdf) · [Editable manuscript](paper.md) · [Exact replay](replay.py) · [Noise illustration](replay_stability.py) · [Lean source](lean/SagnacMirror.lean)

The Lean source concerns supporting derivative and algebraic identities, not the full ODE recovery or stability theorem. It was **not kernel-checked** here. The synthetic noise replay illustrates the theorem but is not its proof. No hardware or priority claim is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
