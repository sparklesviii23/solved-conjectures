# 295 · Baste et al., Question 37 - Superlinear pathwidth for edge covers by shortest paths

**Status: Disproved**

Both linear bounds fail. For every sufficiently large $k$, a connected simple graph of maximum degree at most 32 has an edge partition into $k$ unique shortest paths and pathwidth at least $c k\log k$ for an absolute constant $c>0$.

The [proof](paper.pdf) uses 16 permutations. Any two sufficiently large disjoint vertex sets have an edge between them. This forces a large bag in each path-decomposition. Deleting the vertices on short cycles leaves enough vertices for this argument. Each remaining permutation gives runs that split into unique shortest paths.

The construction gives a lower bound. The optimal growth rate is not determined here.

See the [question and source](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. The check tests the deletion and partition steps on 12 smaller graphs made from two permutations. Breadth-first search checks 16,655 paths. These examples test the construction steps. The existence proof for high pathwidth uses the probability estimates in the paper.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
