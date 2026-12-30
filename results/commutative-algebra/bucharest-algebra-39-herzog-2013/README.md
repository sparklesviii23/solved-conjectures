# ALGEBRA-39: Conjecture 2.1

## Equations of a numerical semigroup tangent cone

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A numerical semigroup is built by adding together numbers from a short list. How many equations describe the geometry of the resulting curve near its singular point? The proposed bound depends only on the distance between the smallest and largest generators. The argument also identifies exactly when equality occurs. A recent preprint by Sato also treats the bound.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1308.4644) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Jürgen Herzog, Dumitru I. Stamate, *On the defining equations of the tangent cone of a numerical semigroup ring* (2013), [arXiv:1308.4644](https://arxiv.org/abs/1308.4644). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> If H is a numerical semigroup, then µ(I_H^*) ≤ binom(wd(H)+1, 2). If µ(H) ≥ 2, then equality holds if and only if there exist integers w, k ≥ 1 such that H = ⟨kw + 1, kw + 2, . . . , (k + 1)w + 1⟩.

## Earlier result

Conjecture 2.1 checked for all 5741 numerical semigroups of width ≤ 8 with smallest generator ≤ 31 (Singular): no counterexample; equality in Conjecture 2.1 exactly on the predicted family. The source checked width ≤ 5. Evidence only, not a proof.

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
