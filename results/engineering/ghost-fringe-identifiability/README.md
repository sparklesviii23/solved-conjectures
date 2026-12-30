# Ghost-Fringe Identifiability

**Original question.** When do calibrated complex dual-comb samples uniquely separate molecular absorption lines from parasitic echoes, and how many samples are needed?

**Research thread:** [Research thread #32](https://github.com/sparklesviii23/solved-conjectures/issues/32).

Exact identification of molecular Lorentzian lines and parasitic echoes in a calibrated additive **complex** dual-comb model. The paper gives a general finite sample guarantee, a sharp threshold for multiple unbounded-delay grids, and optimal fixed-design sample counts for clock-lattice echoes. The clock-lattice design can require wider bandwidth.

[Paper (PDF)](paper.pdf) · [Editable manuscript](paper.md) · [General replay](verify.py) · [Clock-lattice replay](verify_clock_lattice.py) · [Lean source](lean/GhostFringe.lean)

The separately pinned Lean project covers supporting algebraic identities only and was **not kernel-checked** in the build environment. The paper and exact replays do not claim laboratory validation, model coverage for arbitrary etalons or intensity-only data, or publication priority.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
