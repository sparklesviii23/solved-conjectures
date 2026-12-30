# ANALYSIS-15: Question 3

## A negative answer to the modified reproducing kernel thesis

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

Testing an operator on a distinguished family of reproducing kernels can miss the behavior of combinations of those kernels. A weighted construction passes the proposed tests while failing the required global bound. This gives a counterexample to the modified reproducing kernel thesis.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/0909.0131) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Anton Baranov, Isabelle Chalendar, Emmanuel Fricain, Javad Mashreghi, Dan Timotin, *Bounded symbols and reproducing kernel thesis for truncated Toeplitz operators* (2009), [arXiv:0909.0131](https://arxiv.org/abs/0909.0131). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 3. Let Θ be an inner function and ϕ ∈ L2 . Assume that ρ(AΘ Θ ϕ ) < ∞. Is Aϕ bounded on KΘ ? In Section 5, we will show that the answer to Questions 1 and 2 may be negative. Question 3 remains in general open.

## Earlier result

Not settled; partial results (rho = max(rho_r, rho_d), the sup of ||A h_lambda|| and ||A h~_lambda|| over lambda in the disc, as in the source). Proved: for fixed Theta, Question 3 is equivalent to Question 2 for real symbols; a positive answer on K_Theta forces ||A|| <= C rho(A) on all bounded truncated Toeplitz operators; Question 2 fails whenever Theta is not a Blaschke product with bounded zero multiplicity (u = Theta/w with w^(M+1) dividing Theta gives rho_r(A_ubar) <= (M+1)^(-1/2), ||A_ubar|| = 1; these have rho_d = 1, so they do not reach Question 3); for interpolating Blaschke products A_phi is bounded iff an explicit weighted Gram matrix is bounded; and for interpolating, chain-sparse zero sequences (e.g. tanh(ns), 1 - q^n) ||A_phi|| <= C rho_r(A_phi) for every phi in L^2, so Questions 2 and 3 both have positive answers there. Round 2 (independently checked): Questions 2 and 3 and their constants (Question 1 up to a factor (1+|a|)/(1-|a|)) are invariant under Frostman shifts and disc automorphisms (Crofoot transform); ||A|| <= C_0 rho(A) for every elementary singular inner function with a universal C_0 (a full proof of the source's sketched Theorem 6.5), hence for zero sets that are conformal images of arithmetic progressions on a horocycle (interpolating, one-component) — while Question 2 fails on the same spaces, so Questions 2 and 3 genuinely differ; the class with a positive answer is closed under multiplication by finite Blaschke products (with a constant depending on the product). Open: inner functions with two or more singular points, infinite products of high-multiplicity factors, singular continuous factors, and one-component Theta in general.

## Earlier verification

Run from this folder:

```bash
read answer.md and answer_r2.md; python -I checks.py; see answer_r2.md §7
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
