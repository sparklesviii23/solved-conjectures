# 256 · Dürrschnabel et al., Question 1 - Unbounded relative dimension of interval orders

**Status: Proved**

There is no uniform bound on the relative dimension of finite interval orders.

Split a row of $2^H$ points into equal halves. Continue until each part is a single point. In each part of size at least two, take the intervals from the points of the left half to the last point of the part.

For each fixed $k$, every subfamily of at least half the intervals contains a canonical interval order $U_k$ when $H$ is large enough. This forces the average frequency in a local realizer to grow without bound.

The bound below 4 in Theorem 1 of *Relative Dimension of Posets* still applies to the canonical orders themselves. A suborder can have larger relative dimension.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The test verifies the counting inequality for every subfamily and every permitted set of marks through height three.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
