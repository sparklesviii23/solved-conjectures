# 246 · Ghiandoni and Giannoni, Remark 5.4 - Maximum 2-scattered subspaces of dimension eight in V(4, q⁶)

**Status: Proved**

For every prime power $q$, there is an eight-dimensional $\mathbb F_q$-subspace of $\mathbb F_{q^6}^4$ that spans the ambient space over $\mathbb F_{q^6}$. Each two-dimensional $\mathbb F_{q^6}$-subspace meets it in dimension at most two over $\mathbb F_q$.

The construction uses a semilinear map on two copies of $\mathbb F_{q^4}$. The square of this map has eigenvalues of degree four over $\mathbb F_q$. This excludes both possible forms of a dependence among three vectors. The proof also gives the upper bound of eight.

- [Question and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite field check](verify.py) and [results](verification.txt)

Run `sh verify.sh` here. The check constructs the fields for $q=2,3,4$ and tests all three-dimensional scalar spaces that contain 1. Each of the 7,162 matrices has rank 24.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
