# 229 · Hladký et al., Problem 7 - Finite cospectral approximations of graphons with equal edge density

**Status: Proved**

Two cospectral graphons have paired finite cospectral approximations if and only if their edge densities are equal. Thus the counterexample asked for in Problem 7 does not exist.

First, rational step functions match a finite list of large eigenvalues. Small additional blocks then balance the remaining spectra and the edge densities. The final construction replaces each edge weight with a bipartite graph. Its extra eigenvalues depend in total only on the sum of the weights and the sum of their squares. Both sums agree.

The result gives convergence in cut distance. The finite graphs in the construction can be very large.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks include two 80-vertex graphs with different degree lists and the same spectrum.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
