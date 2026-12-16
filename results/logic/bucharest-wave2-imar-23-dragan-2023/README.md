# WAVE2_IMAR-23: Open question (Sect. 3.3, central vertex)

**Status: PARTIAL**

Source: Feodor F. Dragan, Guillaume Ducoffe, *alpha_i-Metric Graphs: Radius, Diameter and all Eccentricities* (2023), [arXiv:2305.02545](https://arxiv.org/abs/2305.02545). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> We leave as an open question whether there exists a linear-time algorithm for computing a central vertex in an α1 -metric graph.

## Result

Answered positively for a large subclass in the literature; no new result here. G. Ducoffe, 'A fine-grained dichotomy for the center problem on Gromov hyperbolic graphs', arXiv:2605.01578 (ICALP 2026), Theorem A: a central vertex can be computed in linear time on 1/2-hyperbolic graphs, which are alpha_1-metric (the algorithm uses the alpha_1-metric property throughout, plus the fact that slices of 1/2-hyperbolic graphs are cliques). Theorem C: under the Hitting Set Conjecture there is no truly subquadratic algorithm on 1-hyperbolic graphs, a class that contains all alpha_1-metric graphs (Dragan-Ducoffe: alpha_1-metric graphs are 1-hyperbolic), so the hardness does not transfer to alpha_1-metric graphs. The linear-time question for all alpha_1-metric graphs remains open (the source gives linear time for (alpha_1,Delta)-metric graphs and subquadratic time in general).

## Replay

Run from this folder:

```bash
none (literature result)
```
