# ANALYSIS-14: Question 2 (Union Problem)

## Increasing Stein unions for flat tube bundles

**Pomirleanu Vlad-Andrei** · **Partial result**

An increasing union of Stein domains need not come with a single defining function that works on every stage. For flat tube bundles over open Riemann surfaces, the bundle structure gives enough control to prove the union is Stein. The general question for singular ambient spaces remains open.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/0905.2343) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mihnea Colţoiu, *The Levi problem on Stein spaces with singularities. A survey* (2009), [arXiv:0905.2343](https://arxiv.org/abs/0905.2343). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let X be a Stein space and D = n∈N Dn an increasing union of Stein open sets. Does it follow that D is itself Stein ?

## Earlier result

Partial results in every dimension (the union problem itself stays open). Proved: near a boundary point that is a quotient singularity, or more generally a point where X is locally a finite image of a manifold, D is Stein (lift to the manifold, Behnke-Stein/Docquier-Grauert upstairs, Narasimhan's finite-map theorem downstairs); a locally Stein D whose singular boundary points are isolated quotient singularities is Stein, with no hypothesis on X away from the boundary (direct construction of an exhaustion); hence the union problem holds whenever every singular point of X on the boundary of D is an isolated quotient singularity; when Sing X is discrete, D is Stein exactly when it is locally Stein at its singular boundary points, and the union problem reduces to a statement about single singular germs; D never contains a punctured neighbourhood of a normal boundary point. The two-dimensional results of GEOMETRY-7 give the case n = 2. Open: non-quotient isolated singularities in dimension >= 3 (e.g. cones over del Pezzo or abelian surfaces) and non-isolated singular boundary points.

## Earlier verification

Run from this folder:

```bash
read answer.md (written proofs; no computation)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
