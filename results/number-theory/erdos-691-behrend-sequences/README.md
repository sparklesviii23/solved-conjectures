# 463 · Erdős Problem #691 - A quotient series for Behrend sequences

**Status: Proved**

A set of positive integers is a Behrend sequence if its multiples have natural density one. The [written proof](PROOF.md) gives a necessary and sufficient series test.

For the $j$th generator $a_j$, divide each earlier $a_i$ by $\gcd(a_i,a_j)$. Use the resulting quotients and the original generators in two harmonic sums. Both sums can stop at $\lceil\sqrt j\rceil$. The proof compares each term of the series with the fraction of previously uncovered integers that $a_j$ covers.

Every fixed positive power of $j$ works as a cutoff after rounding up. A counterexample gives the exact limit of this reduction for nondecreasing cutoffs. The test still requires an infinite series.

See the [problem statement and scope](problem.md). The proof is written only. It has not been independently reviewed or formalized.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
