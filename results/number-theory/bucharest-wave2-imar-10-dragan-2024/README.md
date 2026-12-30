# WAVE2_IMAR-10: Conjecture (Introduction, f(i))

## Coherence of opposite intervals in the αᵢ hyperbolicity problem

**Pomirleanu Vlad-Andrei** · **Partial result**

A local constraint on shortest paths is conjectured to control how far the whole graph is from a tree in the four-point sense. The proposed bound holds in a stronger form for bipartite graphs. Any counterexample in the general case must satisfy a specific pattern on all four sides.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2404.14792) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Feodor F. Dragan, Guillaume Ducoffe, *alpha_i-Metric Graphs: Hyperbolicity* (2024), [arXiv:2404.14792](https://arxiv.org/abs/2404.14792). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> best estimate on function f is linear, but it is probably not tight. We conjecture the right upper bound to be f (i) = i+1 2 , that would be sharp. In Section 4, we prove this conjecture if i ≤ 1. [PDF renders f(i) = (i+1)/2 as stacked fraction]

## Earlier result

Not settled; partial results. Proved: delta <= (3i+1)/2 for every alpha_i-metric graph (half better than the source for even i); the bound (i+1)/2 would be sharp (triangular (k,k)-grids have alpha = k-2 and 2 delta = k-1); the conjecture is equivalent to a slice statement L_i (d(a,b) <= g(a) + g(b) + i + 1), via the source's injective-hull lemmas, and holds for Helly graphs. Evidence: no counterexample among all connected graphs with n <= 9 (4.4 10^7 labelled graphs) and in local searches up to n = 40. Round 2 (proved): if x lies on a geodesic from u to v, d(u,y) = d(u,x) and d(v,y) <= d(v,x) + k, then d(x,y) <= k + i + 1 (sharpening the source's k + i + 2); hence the one-point statement R_i and the conjectured four-point inequality hold whenever the fourth point is one-sided, geodesic triangles are (3i+2)-thin (source: 3i+3), and a minimal counterexample to R_i is a balanced two-sided corner with explicit distances. Open: the two-sided case of R_i (which would give delta <= i + 1/2) and L_i for i >= 2.

## Earlier verification

Run from this folder:

```bash
read proof.md and proof_r2.md; ./replay.sh and r2/replay_r2.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
