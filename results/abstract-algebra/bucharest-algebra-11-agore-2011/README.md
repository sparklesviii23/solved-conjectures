# ALGEBRA-11: Problem 4.5

**Status: DISPROVED**

Source: A. L. Agore, S. Caenepeel, G. Militaru, *The center of the category of bimodules and descent data for non-commutative rings* (2011), [arXiv:1108.3176](https://arxiv.org/abs/1108.3176). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let V be a finite dimensional vector space over a field k and let Ω ∈ End(V^{(2)}) be a solution of the quantum Yang-Baxter equation such that Ω^3 = Ω. Does there exist an algebra A and a right A ⊗ A-coaction on V such that Ω is given by (17)?

## Result

No. Every Ω that comes from an A⊗A-comodule fixes n⊗n for nonzero coinvariant n, and has rank ≥ dim V. So Ω = 0 and, in characteristic ≠ 2, the invertible solution Ω = −τ (minus the flip) satisfy QYBE and Ω³ = Ω but do not arise. A structure lemma (V ≅ N⊗A) characterizes the solutions that arise. Over F_2 with dim V = 2: 215 of 228 solutions do not arise.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/enum.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
