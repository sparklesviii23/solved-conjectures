# ALGEBRA-66: Remark 3.12 (conjecture)

## Exact Stanley length for arbitrary monomial ideals on three generators

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Three monomials can have the same degrees as another triple while sharing their variables differently. That overlap affects the shortest Stanley decomposition. Sorting the three exponents of each variable gives a formula that accounts for overlap and recovers the proposed degree formula in the complete intersection case.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2507.17935) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mircea Cimpoeaş, *On the Stanley length of monomial ideals* (2025), [arXiv:2507.17935](https://arxiv.org/abs/2507.17935). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let d_i = deg(u_i), 1 ≤ i ≤ 3, and assume that d_1 ≤ d_2 ≤ d_3. According to Theorem 2.21 and Proposition 2.22, it follows that slength(I) ≤ min{d_1 + d_1 d_2, d_1 + d_2 + d_3} + 1. We can conjecture that slength(I) = min{d_1 + d_1 d_2, d_1 + d_2 + d_3} + 1. [I ⊂ S monomial ideal with G(I) = {u_1, u_2, u_3}]

## Earlier result

Proved for all degrees d1 ≤ d2 ≤ d3 ≤ 5. The lower bound is a linear-programming dual certificate (rational weights on squarefree monomials of the polarized ideal, at most 1 on every interval, total equal to min{d1+d1d2, d1+d2+d3}+1), verified in exact arithmetic for each case; the upper bound is the source's. Open for d3 ≥ 6.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && python3 -I lp2.py 2 3 4
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
