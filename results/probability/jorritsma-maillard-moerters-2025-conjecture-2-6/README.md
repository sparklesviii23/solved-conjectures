# 221 · Jorritsma, Maillard and Mörters, Conjecture 2.6 - Largest component of a barely supercritical growing random graph

**Status: Proved**

Fix $0\le\gamma<1/2$ and let $\beta_c=1/4-\gamma/2$. Suppose $\beta_n\to\beta_c$ and $\liminf 4\beta_c(\beta_n-\beta_c)(\log n)^2>\pi^2$. The size of the largest component divided by

$$
n\exp\left(-\frac{\pi}{2\sqrt{4\beta_c(\beta_n-\beta_c)}}\right)
$$

converges in probability to a finite positive constant that depends only on $\gamma$.

The proof gives the constant by two integrals of a solution of a differential equation. It then explores all components that meet a small set of the oldest vertices. Independent exponential thresholds control the size of their union. A further set of independent edges joins almost all of the union into one component.

- [Question, model and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The exact checks concern exploration and the comparison of thresholds. They do not establish the asymptotic formula.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
