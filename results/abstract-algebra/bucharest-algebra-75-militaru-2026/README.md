# ALGEBRA-75: Remark 3.4 (open problem)

**Status: PARTIAL**

Source: G. Militaru, *Centralizers of maps as automorphism groups of Yang–Baxter solutions* (2026), [arXiv:2611.03380](https://arxiv.org/abs/2611.03380). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> In general, finding, for a given finite group G, the smallest set on which G is the automorphism group of a solution of the braid equation is an open problem (see [16, Section 3]).

## Result

The lower bound mu(G) (minimal faithful permutation degree) is not sharp: nu(A_n) >= n+1 > mu(A_n) = n for all n >= 5, and nu(A_5) >= 11, where nu(G) is the least |X| with Aut(X,R) = G. Tool: if G <= K have the same orbits on X^2 and pair stabilisers with the same fixed points, every G-equivariant R is K-equivariant. All faithful A_5 actions of degree <= 10 are excluded (lemma, plus exhaustive search of the 400 equivariant maps on 2-subsets). The bound is attained for A_4 (nu = 4). The exact value of nu(G) in general stays open.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/lemma.py; python3 -I code/equiv.py; python3 -I code/deg10.py
```
