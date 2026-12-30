# 306 · Karpelevitch, Sections 3.4 and 5 - At most 330 items in eleven adaptive quantitative group tests with two defectives

**Status: Partially proved**

The maximum population is between **328 and 330**. The source gives the strategy for 328 items. The computer-assisted proof here excludes 331 items and all larger populations. **The cases of 329 and 330 remain open in this entry.**

A test returns the number of defective items in a subset. The next test can depend on this count. The strategy must find both defective items in every case.

## Proof

After the first test gives a count of one, the possible pairs form a complete bipartite graph. Each later test gives three smaller graphs. The proof assigns integer costs to their components. A solvable graph must pass every cost bound.

The cost bounds leave 155 candidate splits on 331 items. The first recursive check leaves three. The second excludes all three. The search keeps a case if it reaches a computation limit.

The argument uses Theorems 3.1 and 3.2 and Table C.1 of [Fedor Karpelevitch, Certified exact bounds for adaptive quantitative group testing with two defectives](https://arxiv.org/abs/2609.38489v1). The [source data](https://doi.org/10.5281/zenodo.23006289) include the strategy for 328 items.

## Files and checks

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [C++17 checker](bound.cpp), [integer inputs](costs.txt) and [recorded result](verified-upper.txt)
- [Python audit](verify.py) and [file checksums](verification.txt)

Run `sh replay.sh` here for the full upper bound. This takes several minutes and needs a C++17 compiler. The checker uses the small-budget results from the paper as inputs.

Run `sh verify.sh` for a short check. It checks the input format, rebuilds costs through four tests and prints the file checksums. It does not repeat the large search.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
