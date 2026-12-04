# Research and verification log

## Target

Blitvić, Kammoun and Steingrímsson, [arXiv:2611.12829v1, §10](https://arxiv.org/html/2611.12829v1#S10), identify the common overlap-two packing counts of patterns 13524 and 24513 as the remaining length-five case. Proposition 10.3 gives the triangle recurrence and row sums. The target here is a **positive measure on the nonnegative real line** representing those sums for every order. The paper's finite tests do not establish this.

## Milestones

1. **Finite checks and blind alleys.** Integer Hankel tests were consistent with positivity but could not prove all orders. Adjacent log-convexity arguments do not control larger minors. A Gamma-factor fit to the row sums was useful for exploration but was not used in the proof.
2. **Diagonal-to-row transfer.** The characteristic formula turned the row-sum transform into a diagonal transform and a boundary term. The essential observation is that repeated differentiation cancels the adverse moving-endpoint term against a divided difference with positive coefficients. The transfer still needed a genuinely positive diagonal law.
3. **Diagonal law.** Factorial rescaling turned the recurrence into an integration system; a gauge exposed the semicircle Jacobi matrix. The Poisson semigroup on the unit 3-sphere provided a rotation-invariant random integral, whose even coordinate moments factor into Catalan moments and radial moments. Gamma and Beta factors yielded the desired diagonal law. Feeding that law into the transfer proved the original row-sum claim.
4. **Packaging audit, 2026-12-04.** Re-derived the coefficient recursions, semigroup normalization, and boundary cancellation from the source triangle. Added an explicit mean-square construction of the random integral and checked the analytic germ at the origin. No experimental data, generated samples, or finite-resolution cutoff is used in the theorem.

## Exact replay

Run python3 verify.py using the Python standard library only. Default run:

~~~text
PASS: diagonal semigroup coefficients n=0..82
PASS: characteristic boundary coefficients j=0..81
PASS: gamma-beta normalization n=0..82, covariance check d[1]=3
PASS: row sums, shift 0, leading Hankel determinants sizes 1..41
PASS: row sums, shift 1, leading Hankel determinants sizes 1..41
PASS: diagonal, shift 0, leading Hankel determinants sizes 1..41
PASS: diagonal, shift 1, leading Hankel determinants sizes 1..41
PASS: diagonal, shift 2, leading Hankel determinants sizes 1..41
Finite arithmetic checks only. The all-orders argument is in proof.md.
~~~
