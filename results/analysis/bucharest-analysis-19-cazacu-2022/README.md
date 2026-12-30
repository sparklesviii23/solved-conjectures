# ANALYSIS-19: Remark 1.1 (Open problems)

## Sharp remainder in the magnetic Hardy inequality

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Magnetic Hardy inequalities compare the energy of a function with its concentration near a singularity. The best possible remainder changes at exponent two. It vanishes below two, equals one at two and reduces to a minimization in one real variable above two.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2201.02482) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristian Cazacu, David Krejčiřík, Nguyen Lam, Ari Laptev, *Hardy inequalities for magnetic p-Laplacians* (2022), [arXiv:2201.02482](https://arxiv.org/abs/2201.02482). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Remark 1.1 (Open problems). The validity of Theorem 1.2 in the cases p ∈ (1, 2) remains an open problem (in this respect, the algebraic inequalities in [5, Lemma 3.1] or [32, Lemma 6 CRISTIAN CAZACU, DAVID KREJČIŘÍK, NGUYEN LAM, AND ARI LAPTEV A.4] could be eventually useful). Also, finding the optimal constant in inequality (1.11) is an interesting open problem. We expect it to be larger than the explicit constant in (1.12) and to depend also on the magnetic field B and d as well.

## Earlier result

First question answered negatively: Theorem 1.2 (Hardy inequality with remainder c(p) int |grad_A(u|x|^{(d-p)/p})|^p |x|^{p-d}) fails for every p in (1,2), every d >= 2 and every compactly supported B (zero flux if d = 2). Outside supp B, A = grad phi; gauge plus radial u = r^{-gamma} v(log r) reduce it to int(|v'-gamma v|^p - gamma^p|v|^p) >= c int |v'|^p; trapezoids with ramps of length L give LHS = O(1/L), RHS = 2 L^{1-p}, ratio O(L^{p-2}) -> 0 (convexity + Taylor bound; numerics confirm ratio*L^{2-p} constant). The optimal constant for p >= 2 remains open.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 -I code/ratio.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
