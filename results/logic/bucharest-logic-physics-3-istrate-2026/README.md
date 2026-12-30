# LOGIC_PHYSICS-3: Open problem 1

## Polynomial-time reachability and recurrence for the binary annihilating walk

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A move flips every bit on a chosen hyperedge, but it is legal only when at least one of those bits is already on. The proposed algorithm decides whether one configuration can reach another and which configurations can recur. It accounts for the legal-move condition as well as linear parity constraints.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1909.12353) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Gabriel Istrate, Cosmin Bonchiş, Mircea Marin, *Interactive Particle Systems on Hypergraphs, Drift Analysis and the WalkSAT Algorithm* (2026), [arXiv:1909.12353](https://arxiv.org/abs/1909.12353). Field: Logic / Proof Mining / Optimization.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Open problem 1. What is the complexity of deciding the following problem: Given connected hypergraph H and two configurations w1 , w2 of an annihilating random walk on H , is w2 is reachable (recurrent) from w1 ?

## Earlier result

Graph case settled: on a connected graph, w2 is reachable from w1 iff w2 = w1, or w1 != 0, |w2| <= |w1| and |w2| = |w1| mod 2 (slides of unlabelled particles connect all configurations of equal size; adjacent pairs annihilate), so reachability on graphs is decidable in linear time. For hypergraphs: complement duality (w1 =>* w2 iff complement(w2) =>* complement(w1)); in random hypergraphs with all edges of size >= 3 the coset condition plus w1 != 0, w2 != all-ones decided reachability in every tested case, but the paper's sunflower example shows small closed sets from degree-one vertices. General hypergraph complexity remains open. New (2026-12-16): undoable moves = an F2 transvection group Gamma (flip a bichromatic edge); a polynomial-time conjugation closure gives Gamma-orbits as components of a guarded flip graph; Theorem: if the closure is full (poly-time checkable; e.g. under an explicit splitting-connectivity condition), reachability is exactly w1 = w2 or (same coset, w1 != 0, w2 != all-ones). Conjectured full for twin-free H with edges >= 3 and min degree >= 2 (2472 cases, n <= 16).

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && python3 -I graph_check.py && python3 -I thm_check.py 11 3000 7 && python3 -I lc_big.py 1 4000 8 16 && python3 -I cstar.py 1 4000 14
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
