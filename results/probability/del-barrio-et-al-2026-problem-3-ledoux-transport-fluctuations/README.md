# 315 · del Barrio et al., Problem 3 - Ledoux’s conjecture on fluctuations of the empirical quadratic transport cost

**Status: Proved**

Let $P_n$ be the empirical distribution of $n$ independent uniform points in the unit square. Let $P$ be uniform measure on that square.

The centered squared Wasserstein distance has the following limiting law.

$$
n\big(W_2^2(P_n,P)-\mathbb E W_2^2(P_n,P)\big)
\ \longrightarrow\
\sum_{\substack{i,j\ge 0\\ i+j>0}}
\frac{G_{ij}^2-1}{\pi^2(i^2+j^2)}
\quad\text{in distribution}.
$$

The variables $G_{ij}$ are independent standard normals. The series converges in mean square. The proof also gives convergence of the variances.

For the uniform cube, the corresponding series over the Neumann eigenvalues works in dimensions one through three. In dimension four and higher the probability of any fixed bounded interval tends to zero at this normalization.

The proof compares the change in transport cost after one sample point moves with the change in a finite sum of squared Fourier coefficients. It uses separate integration by parts arguments in dimension four and in higher dimensions.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and `shasum`. The checks include exact rational tests of the replacement inequalities and sample derivatives. The distributional assertions follow from the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
