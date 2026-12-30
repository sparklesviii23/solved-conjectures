# LOGIC_PHYSICS-16: Open Problem 1

**Status: DISPROVED**

Source: Gabriel Istrate, *Some Remarks on Almost Periodic Sequences and Languages* (2022), [arXiv:2211.14613](https://arxiv.org/abs/2211.14613). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Open Problem 1 Are Semenov-type results true for the families Mf , SM2 ?

## Result

Answered negatively. In the source, a 'Semenov-type result' for a family F is the decidability of L1 = L2 for L1 in F and L2 regular (Semenov's theorem gives it for unambiguous context-free languages; Corollary 3 uses exactly this). Negative answer for the full families: Mf (matrix languages of finite index) and SM2 (simple matrix languages) contain all linear context-free languages (linear grammars have index 1 / degree-1 simple matrix grammars), and for linear languages L = Sigma^* is undecidable (the strings that are not valid alternating-reversal computation histories of a Turing machine form a finite union of linear languages, equal to Sigma^* iff the machine accepts nothing). Hence equality of a language in Mf or SM2 with a given (even fixed) regular language is undecidable, so no Semenov-type decision procedure exists. Semenov's theorem concerns unambiguous context-free languages; whether it extends to unambiguous subfamilies of Mf, SM2 is not addressed. Only the question for unambiguous subfamilies of M_f, SM_2, which the source does not ask, is left open.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
(argument only)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
