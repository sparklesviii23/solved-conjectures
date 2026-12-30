# Dark-Row FROG

**Original question.** What is the fewest fixed scalar intensity readings needed for generic noiseless aperiodic SHG FROG recovery, and can zero delay be omitted?

**Research thread:** [Research thread #34](https://github.com/sparklesviii23/solved-conjectures/issues/34).

For noiseless aperiodic SHG FROG on a known window of N complex time samples (N≥5), exactly **2N** scalar intensities are necessary and sufficient for almost-everywhere determination modulo global phase, conjugate reversal and alternating sign among fixed layouts. The upper bound needs only delays 1 and 2. The lower bound covers all fixed layouts, including zero delay. Adaptive designs, uniform noise stability and hardware are outside scope.

[Paper (PDF)](paper.pdf) · [Editable manuscript](paper.md) · [Two-delay replay](replay_two_delays.py) · [Symmetry replay](replay_symmetry.py) · [Lean source](lean/DarkRowFROG.lean)

Lean covers supporting algebra only; it was **not kernel-checked** here. The parity and algebraic-geometric arguments are in the written paper. No publication priority is claimed.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
