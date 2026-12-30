# WAVE2_IMAR-27: Question 2.7

## Real-analytic cut loci with prescribed intrinsic edge lengths

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A cut locus records where shortest paths from a point cease to minimize distance. A construction realizes a finite connected graph as such a locus on a closed real-analytic surface while preserving each prescribed edge length. The distinction between length along an edge and distance through the surface is essential.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1103.1759) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Jin-ichi Itoh, Costin Vîlcu, *Every graph is a cut locus* (2011), [arXiv:1103.1759](https://arxiv.org/abs/1103.1759). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 2.7 Several open questions naturally arise from Theorem 2.6. i) Can the metric of the surfaces SG , realizing G as a cut locus, be chosen analytic? See the result of S. B. Myers [24] mentioned in the introduction. ii) Cut loci on Riemannian surfaces may be quite large sets, see the introduction. Can Theorem 2.6 be extended to infinite graphs? iii) Can Theorem 2.6 be extended to higher dimensions?

## Earlier result

Part (iii) answered negatively in its literal form (paper.pdf): if a finite connected graph G is the cut locus of a point p in a compact connected Riemannian n-manifold M with n >= 3, then G is a tree. Proof: M minus p deformation retracts onto the cut locus, so H_{n-1}(M minus p; Z/2) = 0; Lefschetz duality gives H^1(M; Z/2) = 0, while H_1(M) = H_1(M minus p) = H_1(G) is free of rank equal to the cycle rank of G (n >= 3). Hence the cycle rank is 0. Parts (i) (analytic metrics) and (ii) (infinite graphs), and which trees occur in dimension >= 3, are not settled.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Earlier verification

Run from this folder:

```bash
none (proof in paper.pdf)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
