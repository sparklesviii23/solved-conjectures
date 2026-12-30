# WAVE2_IMAR-23: Open question (Sect. 3.3, central vertex)

## Linear-time local center search and universal vertices in all interval slices

**Pomirleanu Vlad-Andrei** · **Partial result**

A central vertex minimizes the greatest distance to any other vertex. The proposed search uses the way shortest paths cross successive distance layers to narrow the candidates. The local search takes linear time, but a linear running time for the whole graph class remains open.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2305.02545) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Feodor F. Dragan, Guillaume Ducoffe, *alpha_i-Metric Graphs: Radius, Diameter and all Eccentricities* (2023), [arXiv:2305.02545](https://arxiv.org/abs/2305.02545). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> We leave as an open question whether there exists a linear-time algorithm for computing a central vertex in an α1 -metric graph.

## Earlier result

Answered positively for a large subclass in the literature; no new result here. G. Ducoffe, 'A fine-grained dichotomy for the center problem on Gromov hyperbolic graphs', arXiv:2605.01578 (ICALP 2026), Theorem A: a central vertex can be computed in linear time on 1/2-hyperbolic graphs, which are alpha_1-metric (the algorithm uses the alpha_1-metric property throughout, plus the fact that slices of 1/2-hyperbolic graphs are cliques). Theorem C: under the Hitting Set Conjecture there is no truly subquadratic algorithm on 1-hyperbolic graphs, a class that contains all alpha_1-metric graphs (Dragan-Ducoffe: alpha_1-metric graphs are 1-hyperbolic), so the hardness does not transfer to alpha_1-metric graphs. The linear-time question for all alpha_1-metric graphs remains open (the source gives linear time for (alpha_1,Delta)-metric graphs and subquadratic time in general).

## Earlier verification

Run from this folder:

```bash
none (literature result)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
