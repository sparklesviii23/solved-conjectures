# 285 · Hume, Conjecture 8.0.3 - Counting single-element coextensions of finite projective geometries

**Status: Proved**

Fix a prime power $q\ge 3$. Shayla Redlin Hume asked for the leading term of the base-two logarithm of the number of coextensions of $\mathrm{PG}(n-1,q)$.

The [proof](paper.pdf) gives the constant

$$
c(q)=\frac{\ln(q-1)-1+1/(q-1)}{\ln 2}\prod_{j=1}^{\infty}(1-q^{-j}).
$$

Each projective basis is a vertex of a hypergraph. Each spanning circuit gives one edge. The proof counts matchings of all sizes. A random order of the edges gives an upper bound on the entropy. Independent marks in successive rounds give the same leading term from below.

The [problem file](problem.md) gives the source and the normalization. The [LaTeX file](paper.tex) contains the argument.

## Checks

Run `sh verify.sh` here with Python 3.9 or later and shasum. The check constructs four small basis hypergraphs. It checks the conditional probabilities for all 1,664 orders of nonempty matchings on the two projective lines. These examples test the identities used in the proof. The limit requires the written argument.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
