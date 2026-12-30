# 173 · Fernandez and Warnke, Problem 4.6.3 - Clique chromatic number of sparse random graphs at polynomial edge probabilities

**Status: Proved**

Let $G_{n,p}$ be the binomial random graph. A clique coloring must give at least two colors to each inclusion-maximal clique of order at least two.

For fixed $0<\varepsilon<1/6$ and $n^{-1/3+\varepsilon}\ll p\ll n^{-\varepsilon}$, put $\rho=\log(1/p)/\log n$. With probability tending to one,

$$\chi_c(G_{n,p})=\left(1-\rho-\min_{j\ge2}\left\{\frac{j\rho}{2}+\frac{np^j}{(j-1)\log n}\right\}+o(1)\right)\frac{\log n}{p}.$$

For example, if $p=n^{-r}$ with fixed $1/4<r<1/3$, the coefficient is $1-3r$. The minimum also covers transitions where the probability that a clique extends affects the leading term.

The upper bound controls the maximal cliques through each remaining vertex. The lower bound finds a clique with no common neighbor outside one color class.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
