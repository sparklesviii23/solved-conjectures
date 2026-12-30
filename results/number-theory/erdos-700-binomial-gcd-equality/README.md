# 465 · Erdős Problem #700 - A prime-power interval test for binomial gcd equality (part i)

**Status: Proved**

This entry covers **part (i)** of the Erdős–Szekeres problem. It characterizes the composite integers $n$ for which the least value of $\gcd(n,\binom nk)$ over $2\le k\le n/2$ equals $n/P(n)$. Here $P(n)$ is the largest prime divisor of $n$.

The [written proof](PROOF.md) separates small and large prime powers. The small powers give a table of permitted residues. The large powers determine the intervals where each table applies. The resulting test uses no binomial coefficients.

The same method computes the exact minimum in time sublinear in $n$. For a fixed cofactor of a large prime, there is also a test that reads the digits of the prime with a fixed amount of memory.

See the [problem statement and scope](problem.md). Part (ii) has a prior answer. Part (iii) remains open here. This written proof has not been independently reviewed or formalized.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
