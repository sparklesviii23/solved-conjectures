# WAVE2_IMAR-31: Question 5.9

**Status: PROVED**

Source: Jin-ichi Itoh, Costin Vîlcu, *On the number of cut locus structures on graphs* (2011), [arXiv:1103.1764](https://arxiv.org/abs/1103.1764). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 5.9 In all examples we considered, the number of orientable CL- structures on a graph G is (even “much”) less than the number of non- orientable CL-structures on G. Is this always true?

## Result

Yes, for every graph with q ≥ 1: O(G) < N(G). A toggle lemma (switching any edge of an orientable strip gives a strip) and a double count give O(G)·m' ≤ k·N(G) with k < m'. For 3-edge-connected graphs N ≥ m'·O. Side result: Lemma 5.1 of the source fails for non-orientable structures (K4 example).

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/check_ON.py 1 && python3 -I code/lemma51_cex.py
```
