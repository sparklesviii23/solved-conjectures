# 128 · Deng–Lorist–Veraar, Problem 5.3 - Sharp lower Fourier interval decompositions in scalar Lᵖ

**Status: Proved**

For $1<p<2$ and $p'=p/(p-1)$, the $\ell^{p'}$ norm of the $L^p$ norms of the Fourier interval projections is at most $C_p$ times the $L^p$ norm of the input. The constant is independent of the interval partition. No smaller outer exponent works.

The proof puts each projection on a separate copy of the circle. It chooses the measure of each copy so that the weak type $(1,1)$ estimate and the $L^2$ estimate hold together. Optimizing these weights gives the endpoint.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover the interpolation exponents, the weight optimization and the projection multipliers.
