# ALGEBRA-64: Question (Introduction, unnumbered)

## Complete-intersection subalgebras of a valuation ring in positive characteristic

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A valuation ring can be too large to describe by finitely many equations. The question is whether each finite collection of its elements lies inside a simpler algebra whose defining equations form a regular sequence. The argument treats positive characteristic and explains how to retain the chosen ground field.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2412.16237) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Dorin Popescu, *Filtered colimits of complete intersection algebras* (2024), [arXiv:2412.16237](https://arxiv.org/abs/2412.16237). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> After Zariski [25] a valuation ring V containing a field K of characteristic zero is a filtered union of its smooth K-subalgebras. When V contains a field K of positive characteristic this result may fail, as we believe. [...] Then we ask if V is a filtered union of its complete intersection K-subalgebras essentially of finite type.

## Earlier result

Answered positively in a special case in the literature, not in general. D. Popescu, arXiv:2507.06743 (Jul 2025), Corollary 18 (= [Popescu, arXiv:2206.00472v9, Corollary 7], Manuscripta Math.): a valuation ring V containing its residue field k, with Z-free value group (e.g. finitely generated), is a filtered union of its complete intersection k-subalgebras. The proof combines Lemma 4 (V cap k(y) is a filtered union of localized polynomial k-algebras when val(y) is a basis of the value group) with Theorem 17 (every immediate extension V' of V is a filtered union of complete intersection V-subalgebras of finite type). The general case (arbitrary subfield K of positive characteristic, value group not Z-free, or V not containing its residue field) stays open. No new result here.

## Earlier verification

Run from this folder:

```bash
none (literature result)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
