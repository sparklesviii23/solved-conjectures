# Generic one-port identification of insulated thermal trees

**Original question.** Can the heater response at one port identify the topology and conductances of an insulated thermal tree when the labeled capacities are known?

**Research thread:** [Research thread #38](https://github.com/sparklesviii23/solved-conjectures/issues/38).

**Proved in the exact insulated-tree model.** Given independently known pairwise-distinct labeled heat capacities, temperature at the heater determines the entire unknown tree and all conductances for almost every positive conductance vector. For an n-vertex catalog, 2n−3 distinct positive-time readings of a single ideal unit-step response suffice when n≥2. An explicit four-node star and path both have all modes visible and nevertheless agree exactly, so the generic qualifier cannot be removed.

- [Paper (PDF)](paper.pdf) · [Editable proof](paper.md)
- [Exact replay](replay.py) · [Verification notes](verification.txt)
- [Lean 4 source](lean/ThermalTree.lean) · [Lean scope and setup](lean/README.md)

Lean covers rational response algebra and the exact alias, not the generic recovery proof or sample-count argument. The source was **not kernel-checked** here. No claims are made about experimental noise, external heat losses, or publication priority.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
