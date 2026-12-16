# 314 · Arguin and Hamdan, Conjecture 1.2 - Fourier coefficients of Gaussian multiplicative chaos for 1/√2 < γ < √2

**Status: Proved**

For each fixed $1/\sqrt 2<\gamma<\sqrt 2$, the complex Fourier coefficients of the measure in the question have a limit in distribution after normalization.

$$
(\log n)^{3\gamma/(2\sqrt 2)} n^{(\sqrt 2-\gamma)^2/2}\,c_n
\ \longrightarrow\ V .
$$

The modulus of $V$ has unbounded support. Thus the absolute value has the nontrivial limit requested in the conjecture. The proof does not give a closed formula for the law.

The main contribution comes from a window around time $\log n$. A bound on pairs of high points reduces the calculation to a finite group of neighboring sites. A Brownian bridge calculation gives the limit for those sites. A local change of one Gaussian variable shows that the limiting modulus can be arbitrarily large.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and `shasum`. The checks test bridge densities, covariance matrices, finite products and scale factors. The probability limits are proved in the paper.
