# ALGEBRA-20: Question 1

**Status: PROVED**

Source: Ana-Loredana Agore, Gigel Militaru, *Bicrossed products, matched pair deformations and the factorization index for Lie algebras* (2014), [arXiv:1312.4018](https://arxiv.org/abs/1312.4018). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let n ≥ 2. Does there exist a Lie algebra h and a matched pair of Lie algebras (gl(n, k), h, ⊳, ⊲) such that gl(n, k) ⋈ h ≅ gl(n + 1, k)?

## Result

Yes, for every n ≥ 1 and every field. The span h of the first row and the last column of gl(n+1) is a solvable Lie subalgebra of dimension 2n+1, and its conjugate by I + E_{N1} is a complement of the canonical gl(n). By the factorization theorem, gl(n+1) ≅ gl(n) ⋈ h.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/explicit.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
