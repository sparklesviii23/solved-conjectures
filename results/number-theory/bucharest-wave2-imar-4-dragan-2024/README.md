# WAVE2_IMAR-4: Conjecture (bow metric implies hyperbolicity)

## A quantitative bow-to-hyperbolicity bound for graphs

**Pomirleanu Vlad-Andrei** · **Proposed proof**

The bow condition limits the detour made by joining overlapping shortest paths. The proposed proof converts that local restriction into an explicit bound on four-point hyperbolicity. The bound depends only on the two bow parameters and is independent of the size of the graph.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2411.16548) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Feodor F. Dragan, Guillaume Ducoffe, Michel Habib, Laurent Viennot, *Bow Metrics and Hyperbolicity* (2024), [arXiv:2411.16548](https://arxiv.org/abs/2411.16548). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> (0, 0)-bow metric whereas they have unbounded hyperbolicity. We conjecture that, in graphs, (λ, µ)-bow metric indeed implies hyperbolicity and show that our conjecture is true for several large families of graphs.

## Earlier result

Not settled; partial results. Proved: graphs embedded in Euclidean space with distortion eta are (lambda, 4 eta + 2 eta diam/(lambda + 1 - eta))-bow (any dimension); the unit-distance grid graphs G_{R,s} on (1/s)Z^2 in [0,R]^2 (s >= 4R) have delta >= 0.41R - 1 and are (lambda, 8 + ceil(4(sqrt2 R + 2)/(lambda - 1)))-bow, so any valid bound satisfies f(lambda, mu) >= (lambda - 1)(mu - 9)/14 - 2 and no linear f exists (the source's linear bound for meshed graphs does not extend to all graphs); discretising the plane gives no counterexample; the conjecture is equivalent to a statement bounding 'windows' of a vertex on a geodesic (one direction uses the source's Theorem 2). Exact computations on 29 graph families and a hill-climbing search (n <= 36) found no counterexample; the source's remark that the grid is not (delta, 2 delta)-bow disagrees with exact values (it is (delta, 0)-bow). Open: the main conjecture.

## Earlier verification

Run from this folder:

```bash
read answer.md; ./replay.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
