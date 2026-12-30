# ANALYSIS-21: Section 5 (open questions)

**Status: DISPROVED**

Source: Cristian Cazacu, *New estimates for the Hardy constants of multipolar Schrödinger operators* (2014), [arXiv:1402.5933](https://arxiv.org/abs/1402.5933). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For instance, we may ask weather Theorem 1.3 is valid for convex domains.

## Result

Negative answer: Theorem 1.3 (mu*(Omega) = N^2/n^2 for boundary poles) does not extend to convex domains. For N = n = 2, the square Q = (-1,1)^2 with poles (0,±1) has mu*(Q) <= 0.9901 < 1, certified by one explicit polynomial test function: exact Dirichlet integral and an exact rational lower Riemann sum (59,509 cells) for the potential integral. By domain monotonicity the same holds for every (e.g. smooth) convex domain containing Q with (0,±1) on its boundary. Galerkin numerics suggest mu*(Q) is about 0.94 or less.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/cert.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
