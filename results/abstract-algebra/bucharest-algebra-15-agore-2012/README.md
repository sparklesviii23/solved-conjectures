# ALGEBRA-15: Question 5

**Status: DISPROVED**

Source: A. L. Agore, C. G. Bontea, G. Militaru, *Classifying bicrossed products of Hopf algebras* (2012), [arXiv:1205.6110](https://arxiv.org/abs/1205.6110). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let A, H1, H2 be Hopf algebras and (A, H1, ⊳1, ⊲1), (A ⊲⊳1 H1, H2, ⊳2, ⊲2) matched pairs of Hopf algebras where A ⊲⊳1 H1 is the bicrossed product associated to the first matched pair. Do there exist two matched pairs of Hopf algebras (H1, H2, ⊳′2, ⊲′2) and (A, H1 ⊲⊳′2 H2, ⊳′1, ⊲′1) such that the canonical map (A ⊲⊳1 H1) ⊲⊳2 H2 → A ⊲⊳′1 (H1 ⊲⊳′2 H2), (a ⊲⊳1 g) ⊲⊳2 h ↦ a ⊲⊳′1 (g ⊲⊳′2 h) is an isomorphism of Hopf algebras?

## Result

No. With A = k[C3], H1 = k[C2], H2 = k[C4] from the exact factorizations S3 = C3·C2 and S4 = S3·C4, the canonical map is not an algebra isomorphism for any choice of matched pairs: it would make span(H1H2) a subalgebra of k[S4], but C2·C4 is not a subgroup.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/s4.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
