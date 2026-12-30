# 268 · Colbois et al., Question 10.7 (10.3) - Sublinear interior nodal length for Steklov eigenfunctions on a smooth plane domain

**Status: Disproved**

The proposed linear lower bound fails in dimension two.
There is one bounded simply connected smooth plane domain with real Steklov eigenfunctions whose eigenvalues $\sigma$ tend to infinity and whose interior nodal lengths are $O((\log \sigma)^2)$.

The construction adds small oscillations to the boundary speed of a conformal map.
At selected frequencies, a constant term persists after the oscillating part of the harmonic extension decays.
A spectral gap controls the difference between the trial function and an exact eigenfunction.
The zeros lie in a thin strip near the boundary.
An estimate for the slopes of the zero curves gives the length bound.

This answers the two-sided question in equation (10.3) of Colbois, Girouard, Gordon and Sher.
The argument leaves the upper bound and the boundary estimate (10.4) undecided.
It gives no counterexample for real analytic boundaries.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Check](verify.py) and [record](verification.txt)

Run `sh verify.sh` here.
The check uses exact rational arithmetic for the Fourier residual of a single perturbation of constant speed and for the slope bounds.
The proof gives the estimates for the infinite sequence and the fixed domain.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
