# 187 · Najt, Conjecture 4.1.2.1 - Largest block of a uniform connected partition of the square grid

**Status: Disproved**

In a uniform connected partition of the $n\times n$ square grid, the expected size of the largest block is $\Theta(\log n)$. The conjecture proposed $\Theta(n)$.

When a block grows from a root, each new vertex has conditional probability at most one half of joining the block. The root block is contained in a subcritical site-percolation cluster under a suitable coupling. A counting argument on disjoint horizontal segments gives a matching lower bound.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exhaustive small-grid checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
