# ALGEBRA-40: Conjecture 2.4

## Comparison of tangent-cone equations with the interval completion

**Pomirleanu Vlad-Andrei** · **Result from the literature**

Filling every gap between the smallest and largest generators changes the curve attached to a numerical semigroup. A comparison theorem shows that the completed interval needs at least as many defining equations for its tangent cone. The report explains how the theorem applies even when the generators share a common divisor.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1308.4644) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Jürgen Herzog, Dumitru I. Stamate, *On the defining equations of the tangent cone of a numerical semigroup ring* (2013), [arXiv:1308.4644](https://arxiv.org/abs/1308.4644). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let H be a numerical semigroup. Then µ(I_H^*) ≤ µ(I_{H̃}^*). [H̃ = interval completion of H as defined in the paper; tilde lost in PDF text]

## Earlier result

Conjecture 2.4 checked for all 5741 numerical semigroups of width ≤ 8 with smallest generator ≤ 31 (Singular): no counterexample; equality in Conjecture 2.1 exactly on the predicted family. The source checked width ≤ 5. Evidence only, not a proof.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && python3 -I run39.py 8 30
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
