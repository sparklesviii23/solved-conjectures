# ALGEBRA-13: Question 3 (Ito theorem for Hopf algebras)

**Status: DISPROVED**

Source: A. L. Agore, C. G. Bontea, G. Militaru, *Classifying bicrossed products of Hopf algebras* (2012), [arXiv:1205.6110](https://arxiv.org/abs/1205.6110). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let (A, H, ⊳, ⊲) be a matched pair between two commutative Hopf algebras. Is the bicrossed product A ⊲⊳ H a meta-abelian Hopf algebra?

## Result

No: a bicrossed product of two commutative Hopf algebras need not be meta-abelian (in the source's sense: a crossed product of two commutative Hopf algebras, and also under the weaker notions of a commutative normal Hopf subalgebra with commutative quotient, commutative coinvariants of the abelianisation, or a commutative commutator subalgebra). Over any field of characteristic != 2, let Sigma = S3 x S3 and J = (1/2)(1x1 + s x 1 + 1 x t - s x t) with s, t transpositions; the dual twist E of the function algebra k^Sigma by J (36-dimensional) is a bicrossed product k^S3 ⋈ k^S3 with both actions non-trivial (matched-pair axioms verified), its abelianisation is k^L with L = <s> x <t>, and the coinvariants k^(Sigma/L) carry the non-commutative product f.g = fg - (1/2)(f - f(s.))(g - g(t.)). Positive: yes when one action is trivial, and for group algebras of abelian groups (Ito's theorem). Open: characteristic 2 and the commutative-cocommutative case.

## Replay

Run from this folder:

```bash
read answer.md; python -I twist.py && python -I kcomm.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
