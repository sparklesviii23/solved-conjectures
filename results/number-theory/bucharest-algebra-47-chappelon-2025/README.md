# ALGEBRA-47: Conjecture 4.3

**Status: DISPROVED**

Source: Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For each 2 ⩽ t ⩽ g, n(g, t) < n(g + 1, t).

## Result

False at t = g for every g ≥ 2: n(g,g) = n(g+1,g) = 1 (e.g. ⟨3,4,5⟩ and ⟨3,5,7⟩). For 2 ≤ t ≤ g−1 (probably the intended range) the strict inequality holds for all g ≤ 46, by an enumeration of all semigroups of genus ≤ 47.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cd code && python3 -I agg.py 47 8
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
