# WAVE2_IMAR-30: Question 5.3

## An orientable cut-locus strip on which no edge can be switched

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

On a flat square torus, the cut locus of a point consists of two loops meeting at one vertex. Both loops have untwisted neighborhoods. Changing the local orientation at the vertex affects both ends of each loop together, so the example has no longitudinal edge.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1103.1764) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Jin-ichi Itoh, Costin Vîlcu, *On the number of cut locus structures on graphs* (2011), [arXiv:1103.1764](https://arxiv.org/abs/1103.1764). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 5.3 Do all orientable CL-structures have longitudinal edges? If yes, estimate their number.

## Earlier result

In an orientable CL-structure every switched edge is longitudinal (no transversal edges), so the number of longitudinal edges is the number of switched non-bridge edges, a cut |δ(U) ∩ E'|. With a planar frame and q ≥ 1 this is at least 1. With a frame whose rotation system is a one-face orientable embedding, the all-unswitched structure has none, so the literal answer depends on the frame.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/check_ON.py 1
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
