# 259 · Dumoncel, Question 3.7.6 - Quasi-isometry of lamplighter groups with a Euclidean factor

**Status: Proved**

Let $E$ and $F$ be nontrivial finite groups and let $m\ge2$. The groups

$$\mathbb Z^{m-1}\times(E\wr\mathbb Z)\quad\text{and}\quad
\mathbb Z^{m-1}\times(F\wr\mathbb Z)$$

are quasi-isometric exactly when $|E|$ and $|F|$ are positive powers of a common integer.

The proof restricts a quasi-isometry to one slice and projects to the lamplighter factor. In the asymptotic cones, the Euclidean fibers are intersections of embedded balls. A separation argument shows that these fibers are preserved. This permits shears in the Euclidean coordinate.

The classification of the ordinary lamplighter factors is due to Eskin, Fisher and Whyte.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Metric tests](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The tests cover the word metric on finite intervals, the radius inequality and the two paths. The topological argument is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
