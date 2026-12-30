# 293 · Barát, Freschi and Tóth, Conjecture 2.9 (v1) - Turán number for strongly non-nested ordered matchings

**Status: Disproved**

A graph on nine ordered vertices has 28 edges and no strongly non-nested matching of size four. The proposed bound is 27.

Take a clique on vertices 1 through 6. Join each of 7, 8 and 9 to each of 1, 2, 3 and 6. Add the edge from 4 to 7. The graph has an ordinary non-nested matching of size four. The counterexample concerns the strong pattern.

The [proof](paper.pdf) gives examples for every $k\ge4$ and $n\ge3(k-1)$. For large $k$ the excess over $(k-1)n$ has order $k^2$. The exact extremal number remains undetermined.

See the [question and source numbering](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. The check tests all 945 four-edge matchings on the nine positions. None of the 72 strong patterns occurs. A separate calculation gives the maximum strong matching size in 152 graphs from the two constructions.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
