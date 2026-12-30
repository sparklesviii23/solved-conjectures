# WAVE2_IMAR-21: Question 12.2

## A positivity test for transitive noninvertible objects

**Pomirleanu Vlad-Andrei** · **Partial result**

The dual of a fusion ring comes with multiplication coefficients whose signs are difficult to predict. A symmetry condition on the noninvertible objects reduces the sign question to an explicit test. The result covers the specified orbits and leaves general nonnegativity open.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2302.07604) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Sebastian Burciu, Sebastien Palcoux, *Burnside type results for fusion categories* (2023), [arXiv:2302.07604](https://arxiv.org/abs/2302.07604). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 12.2. Is the dual of the Grothendieck ring of a complex fusion category always RN?

## Earlier result

Not settled; partial results. The source normalises the dual with mu_1 = FPdim and needs only a commutative Grothendieck ring, so RN-ness depends only on the ring; Galois conjugates and Deligne products give no counterexample, and a counterexample needs a ring with no unitary categorification. Proved: for a modular category, p^_k(i,j) = (d_s d_k/(d_i d_j)) [x_i x_j x_s^-1]_k with s the FPdim label, so pseudo-unitary modular categories have RN duals. Integral fusion categories of prime-power FPdim are group-theoretical (cited) hence unitary, so the non-RN rings found for Question 12.3 (WAVE2_IMAR-22, all 50 of them) have no categorification. Under the categorical-dimension normalisation (not the source's) the answer would be no: Yang-Lee gives p^ = -(1+sqrt 5)/2. Quantum-group categories at non-standard roots of unity (G2, B2, B3, C3, rank <= 42) all have RN duals. Round 2 (independently checked): every pseudo-unitary braided fusion category has an RN dual, and so does any braided category with a pseudo-unitary Galois conjugate; RN duals pass to based subrings; a modular category whose S-matrix has a signed-permutation symmetry moving the unit to the FPdim label has an RN dual (Galois symmetry is a special case), and the sign statement for all modular categories would settle the question for all spherical braided categories (via the Drinfeld centre); the sign condition reduces to rational numbers and holds exactly for all 74 quantum-group categories tested (types A1-A3, B2-B4, C3, G2), including G2 and B3 cases with no pseudo-unitary Galois conjugate. Open: the sign statement for all modular categories, and non-braided categories whose ring has no unitary categorification.

## Earlier verification

Run from this folder:

```bash
read answer.md and answer_r2.md; bash run_r2.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
