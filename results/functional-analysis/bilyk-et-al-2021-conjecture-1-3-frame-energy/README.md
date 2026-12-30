# 304 · Bilyk et al., Conjecture 1.3 - Finite support for real p-frame energy at irrational exponents and up to p = 3

**Status: Partially proved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

On the real unit sphere in any dimension $d\ge 2$, every minimizing probability measure has finite support in the following cases.

- The exponent $p>0$ is irrational.
- The exponent satisfies $0<p\le 3$ and $p\ne 2$.

For irrational exponents, the argument applies to any set where the kernel is positive semidefinite. It uses complex analytic continuation. For rational exponents between 2 and 3, the proof bounds the effect of scalar products that change sign. A comparison on a great circle then excludes an accumulation point.

**Remaining case** — The proof does not cover all rational non-even exponents above 3. It concerns real spheres.

Run `sh verify.sh` here with Python 3. The finite checks cover selected orders of vanishing, signs of binomial coefficients, and the cubic tangent formula. They do not verify the analytic continuation argument. Independent review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
