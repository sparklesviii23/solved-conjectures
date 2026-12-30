# B-IR-2: Conjecture 4.6

## Dual defective manifolds, the coindex-four case and a new secant obstruction

**Pomirleanu Vlad-Andrei** · **Partial result**

The question asks whether two general points of a projective variety lie on a large enough quadric inside it. The proposed proof covers the range where the dimension exceeds the dual defect by at most eight. A further restriction narrows the possible cases beyond that range.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1209.2049) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Paltin Ionescu, Francesco Russo, *On dual defective manifolds* (2012), [arXiv:1209.2049](https://arxiv.org/abs/1209.2049). Field: Algebraic Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> ([IR2]) Any dual defective manifold with cyclic Picard group is a LQELM.

## Earlier result

Proved for coindex <= 3 (k >= n - 6), which covers every n <= 8: such a prime Fano dual defective manifold is a linear section of G(1,4), S^10 or G(1,5), hence LQEL with secant defect k + 2 (lemmas: smooth complete intersections are not dual defective; every smooth linear section with positive remaining defect of a rank-2 Hermitian symmetric space is LQEL). Round 2 (independently checked, with two one-line repairs of the key lemma): if a general hyperplane section of a smooth X is LQEL with defect >= 2 then X is LQEL with defect one more; a general hyperplane section of a dual defective X has dual defect k-1; hence for each coindex the conjecture holds iff it holds for dual defect k = 1, and in coindex 4 it reduces to (n, k) = (9, 1); the homogeneous and horospherical candidates of coindex 4 and their linear sections are LQEL or not dual defective (G(3,6) not dual defective by an exact Hessian rank). Open: (n, k) = (9, 1) in coindex 4, and coindex >= 5. See solve/B-IR/answer.md.

## Earlier verification

Run from this folder:

```bash
read answer.md (written proofs; helper scripts coindex_homog.py, horo_index.py); answer_r2.md with r2_hessian.py, r2_horo_table.py, r2_arith.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
