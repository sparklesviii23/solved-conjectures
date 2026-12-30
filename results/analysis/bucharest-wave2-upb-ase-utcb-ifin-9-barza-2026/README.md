# WAVE2_UPB_ASE_UTCB_IFIN-9: Remark 3.11 (best constant A_{p,s})

## The maximal Lorentz sequence norm constant by a scalar root with certified relative error

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Averaging the first few entries of a sequence changes its weighted size. The question asks for the largest possible amplification. In one range the answer is the usual conjugate exponent. In the remaining range a scalar equation gives the constant with a controlled relative error.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2603.25856) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Sorina Barza, Anca-Nicoleta Marcoci, Liviu-Gabriel Marcoci, *Discrete reversed Hardy inequalities and Hölder estimates in Lorentz sequence spaces* (2026), [arXiv:2603.25856](https://arxiv.org/abs/2603.25856). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Remark 3.11 (The converse estimate). Inequalities (3.2) and (3.6) compare the standard and the maximal Lorentz norms for non-negative sequences. An estimate of the form ∥x∥∗p,s ≤ Ap,s ∥x∥p,s holds, for all 1 < p, s < ∞, with some finite constant Ap,s . [...] For p = s the estimate reduces to the classical discrete Hardy inequality and the best constant is Ap,p = p′ ; see [9]. For p ≠ s the test sequences xn = n^{−1/p−ε} , ε → 0+ , show that no constant smaller than p′ is admissible, but the value of the best constant seems to be unknown; compare [6, Remark 2] and [10, Corollary, p. 270].

## Earlier result

The best constant satisfies A_{p,s} ≥ ζ(1 + s/p')^{1/s} (test sequence (1,0,0,…)), which exceeds p' for every p and all s > 1 near 1; e.g. A_{3,1.01} ≥ 2.09 > 1.5. So p' is not the best constant in general. The exact value is not determined.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && python3 -I check.py && python3 -I ratio.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
