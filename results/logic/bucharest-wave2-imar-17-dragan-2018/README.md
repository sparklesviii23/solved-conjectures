# WAVE2_IMAR-17: Open problem (radius certificates = whole vertex set)

**Status: PROVED**

Source: Feodor F. Dragan, Guillaume Ducoffe, Michel Habib, Laurent Viennot, *Certificates in P and Subquadratic-Time Computation of Radius, Diameter, and all Eccentricities in Graphs* (2018), [arXiv:1803.04660](https://arxiv.org/abs/1803.04660). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> set of nodes is the unique radius certificate of G. The characterization of all graphs such that their only radius certificate equals the whole set of nodes remains open.

## Result

Characterization: V is the only radius certificate of a connected graph G iff every vertex has exactly one vertex at distance diam(G) (diametrical graphs); then G is self-centered, |V| is even and the eccentric-vertex map is a fixed-point-free involution. Short proof (singleton coballs; a geodesic argument forces self-centeredness). Exhaustive check of all connected labelled graphs with n <= 8 agrees (3, 75, 3465 qualifying graphs for n = 4, 6, 8; none for odd n). Note: odd cycles do not qualify, so the source's 'cycle' example holds for even cycles.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
cc -O3 -o eq code/eq.c && ./eq 8
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
