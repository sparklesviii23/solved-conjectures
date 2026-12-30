# LOGIC_PHYSICS-4: Open Problem (end of paper)

**Status: DISPROVED**

Source: Ulrich Kohlenbach, Laurenţiu Leuştean, *The approximate fixed point property in product spaces* (2005), [arXiv:math/0510563](https://arxiv.org/abs/math/0510563). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Open Problem: Are there unbounded convex subsets of some hyperbolic space which have the UAFPP for all nonexpansive mappings T : C → C?

## Result

Negative answer: in any hyperbolic space (W1)-(W4), a nonempty convex C has the UAFPP for nonexpansive maps iff C is bounded. For unbounded C, x in C, far y with r = rho(x,y), lambda = b/r, the map T(z) = W(z,y,lambda) is a (1-lambda)-contraction of C with rho(x,Tx) = b, and every (b/2)-approximate fixed point lies within r/2 of y, hence at distance >= r/2 from x, which is unbounded in r. Short proof; no computation.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
(proof only; see paper.tex)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
