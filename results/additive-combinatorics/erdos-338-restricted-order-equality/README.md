# 467 · Erdős Problem #338 - Equality of ordinary and restricted orders of an additive basis (part iii)

**Status: Proved**

This entry treats the equality question only. Let $A$ be an asymptotic additive basis of order $h$. When can every sufficiently large integer be written with at most $h$ **distinct** terms of $A$?

For $h\ge2$ the [written proof](PROOF.md) gives a test using only ordinary sums. Start with a fixed set of integers. For each member of $A$, add a set that depends on that member alone. The resulting basis has ordinary order $h$ if the two orders of $A$ agree. Otherwise it has order $h+1$.

The construction preserves individual gaps. Each sufficiently large integer missed by restricted sums gives exactly one integer missed by ordinary sums of at most $h$ terms in the new basis. There are no other large gaps.

A second test uses periodic colorings. On an interval up to $N$, a logarithmic number of colorings of logarithmic period suffices. Both bounds are sharp for this test, even for bases of positive lower density.

See the [problem statement and scope](problem.md). The proof has not been independently reviewed or formalized.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
