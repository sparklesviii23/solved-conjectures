# B-MIL-1: Problem 1

## Natural extensions on a disjoint union of Yang–Baxter solutions

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Two separate solutions of the Yang–Baxter equation specify what happens when both inputs come from the same set. A rule for mixed pairs extends the solutions to the union. Checking the possible locations of three inputs verifies compatibility with the quantum form of the equation.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2610.30845) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Gigel Militaru, *Bipartite solutions of the set-theoretic Yang--Baxer equation* (2026), [arXiv:2610.30845](https://arxiv.org/abs/2610.30845). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Can the family (Ri)i∈I of YB-solutions on the components Xi be extended, in a natural way, to a YB-solution on the whole set X?

## Earlier result

A canonical extension always exists: R(x,y) = R_i(x,y) if x,y lie in the same block X_i, and R(x,y) = (y,x) otherwise, is a solution of the braid equation on X (case check on the colour pattern of (x,y,z): all equal uses R_i; two equal reduces to R_i combined with flips, e.g. (x,y,z) with x,y in X_i gives (z,R_i(x,y)) on both sides; all distinct is the braid relation of the flip); confirmed exhaustively on 3,785 gluings of solutions on 1- and 2-element blocks. It is functorial for maps preserving the partition. The source's research programme asks for gluings that mix the blocks (e.g. bi-connected ones); that version is not addressed.

## Earlier verification

Run from this folder:

```bash
python3 -I code/glue.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
