# 226 · Austin et al., Section 6 - EXPSPACE-completeness of two-player temporal explorability with existential Presburger schedules

**Status: Disproved**

The proposed PSPACE upper bound fails for the full symbolic input language. Two-player explorability is EXPSPACE-complete. The proof also covers reachability and generalized reachability.

A short formula can specify an edge schedule whose least eventual period is doubly exponential. This affects the period estimate used in Theorem 13 of the source. The proof gives a separate complexity lower bound. It uses consecutive rounds to recover information about the block number and to evaluate a sequence of permutations on five symbols.

The result assumes that each move takes one unit of time. A player can wait only when the graph permits it. With a known polynomial bound on the bit lengths of the threshold and period, the paper gives a PSPACE algorithm.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks cover the permutations, the clock arithmetic and the conversion from reachability to exploration.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
