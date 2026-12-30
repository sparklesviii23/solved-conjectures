# Tetrahedral local discrimination (PE5)

**Original question.** Can a finite-round local protocol reach the separable success probability for the posed tetrahedral discrimination problem, PE5?

**Source:** [PE5](https://openquantumproblems.com/np/PE5)

**Research thread:** [Research thread #27](https://github.com/sparklesviii23/solved-conjectures/issues/27).

**Proved affirmatively.** A weak tetrahedral measurement by Bob, a conditional trine by Alice, and a final measurement by Bob attain the separable success probability. Two classical messages suffice. The exact probability at the [posed angle](https://openquantumproblems.com/np/PE5) is $(1+1/\sqrt2)/4$. The construction also works for the entire interval $0\le\theta\le\pi/4$.

- [Paper (PDF)](paper.pdf) · [Editable proof](paper.md)
- [Exact Python replay](replay.py) · [Audit and reproduction](AUDIT.md)
- [Lean 4 source](lean/TetrahedralLOCC.lean) · [Lean scope and setup](lean/README.md)

The Lean source covers the finite vector identities, not the quantum-instrument optimality theorem. It was **not kernel-checked** in the production environment. The proof is independent of the illustrative exact replay; priority and lab implementation are not claimed.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
