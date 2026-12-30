# ALGEBRA-75: Remark 3.4 (open problem)

## The minimum braid-solution degree as a finite formula, and the exact value for the alternating group of degree five

**Pomirleanu Vlad-Andrei** · **Proposed proof**

How few points can carry a braid equation whose symmetries form a prescribed finite group? An explicit construction bounds the search, and a finite test finds a smallest example. For the alternating group on five letters the proposed minimum is twelve points.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2611.03380) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: G. Militaru, *Centralizers of maps as automorphism groups of Yang–Baxter solutions* (2026), [arXiv:2611.03380](https://arxiv.org/abs/2611.03380). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> In general, finding, for a given finite group G, the smallest set on which G is the automorphism group of a solution of the braid equation is an open problem (see [16, Section 3]).

## Earlier result

The lower bound mu(G) (minimal faithful permutation degree) is not sharp: nu(A_n) >= n+1 > mu(A_n) = n for all n >= 5, and nu(A_5) >= 11, where nu(G) is the least |X| with Aut(X,R) = G. Tool: if G <= K have the same orbits on X^2 and pair stabilisers with the same fixed points, every G-equivariant R is K-equivariant. All faithful A_5 actions of degree <= 10 are excluded (lemma, plus exhaustive search of the 400 equivariant maps on 2-subsets). The bound is attained for A_4 (nu = 4). The exact value of nu(G) in general stays open.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/lemma.py; python3 -I code/equiv.py; python3 -I code/deg10.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
