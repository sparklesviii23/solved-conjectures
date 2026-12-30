# WAVE2_IMAR-16: Open question (Sect. 3, approximate diameter certificates)

**Status: DISPROVED**

Source: Feodor F. Dragan, Guillaume Ducoffe, Michel Habib, Laurent Viennot, *Certificates in P and Subquadratic-Time Computation of Radius, Diameter, and all Eccentricities in Graphs* (2018), [arXiv:1803.04660](https://arxiv.org/abs/1803.04660). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> e 1/k ) in any graph with The existence of a (2 − 1/k)-approximate diameter certificate of size O(n diameter divisible by k remains an open question for k > 2.

## Result

The question has a negative answer for every k > 2: there are graphs with diameter divisible by k for which every (2 - 1/k)-approximate diameter certificate (a vertex set X with min_{x in X} d(v,x) + e(x) <= (2 - 1/k) D for all v) has size polynomially larger than n^(1/k). Base graph G_3(p): p cliques of size p with edges (i,j)-(j,i); n = p^2, every eccentricity is 3, and every vertex is within distance 2 of at most two diagonal vertices (i,i), so a 5/3-approximate certificate needs at least p/2 = sqrt(n)/2 vertices. For general k, Cartesian products of floor(k/3) copies of G_3 with complete graphs give diameter and all eccentricities k and a lower bound n^(1/(k - floor(k/3)))/(k - floor(k/3)). The paper's Question 1 (size O~(m^(1/k)), any graph) also fails for every k >= 6. Positive: every graph has a certificate of size O(sqrt(n) log n) for each k >= 3 (tight for k = 3), a chain lemma gives O~(n^(1/3)) at D = 4, and Question 1 holds for diameters 3 and 4; Question 1 for k = 3, 4, 5 is otherwise open.

## Replay

Run from this folder:

```bash
read answer.md; python -I verify_family.py && python -I experiments.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
