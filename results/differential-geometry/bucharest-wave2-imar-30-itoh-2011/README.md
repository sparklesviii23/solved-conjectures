# WAVE2_IMAR-30: Question 5.3

**Status: PARTIAL**

Source: Jin-ichi Itoh, Costin Vîlcu, *On the number of cut locus structures on graphs* (2011), [arXiv:1103.1764](https://arxiv.org/abs/1103.1764). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 5.3 Do all orientable CL-structures have longitudinal edges? If yes, estimate their number.

## Result

In an orientable CL-structure every switched edge is longitudinal (no transversal edges), so the number of longitudinal edges is the number of switched non-bridge edges, a cut |δ(U) ∩ E'|. With a planar frame and q ≥ 1 this is at least 1. With a frame whose rotation system is a one-face orientable embedding, the all-unswitched structure has none, so the literal answer depends on the frame.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check_ON.py 1
```
