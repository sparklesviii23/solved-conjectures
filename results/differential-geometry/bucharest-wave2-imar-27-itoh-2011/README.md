# WAVE2_IMAR-27: Question 2.7

**Status: PARTIAL**

Source: Jin-ichi Itoh, Costin Vîlcu, *Every graph is a cut locus* (2011), [arXiv:1103.1759](https://arxiv.org/abs/1103.1759). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 2.7 Several open questions naturally arise from Theorem 2.6. i) Can the metric of the surfaces SG , realizing G as a cut locus, be chosen analytic? See the result of S. B. Myers [24] mentioned in the introduction. ii) Cut loci on Riemannian surfaces may be quite large sets, see the introduction. Can Theorem 2.6 be extended to infinite graphs? iii) Can Theorem 2.6 be extended to higher dimensions?

## Result

Part (iii) answered negatively in its literal form (paper.pdf): if a finite connected graph G is the cut locus of a point p in a compact connected Riemannian n-manifold M with n >= 3, then G is a tree. Proof: M minus p deformation retracts onto the cut locus, so H_{n-1}(M minus p; Z/2) = 0; Lefschetz duality gives H^1(M; Z/2) = 0, while H_1(M) = H_1(M minus p) = H_1(G) is free of rank equal to the cycle rank of G (n >= 3). Hence the cycle rank is 0. Parts (i) (analytic metrics) and (ii) (infinite graphs), and which trees occur in dimension >= 3, are not settled.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
none (proof in paper.pdf)
```
