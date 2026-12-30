# 238 · Ashmore, Dyer and Milley, Section 6 - A finite subgraph characterization of every fixed cat number in Cat Herding

**Status: Proved**

For each integer $k\ge4$, two finite lists of ordinary subgraphs characterize the graphs with cat number $k$. The graph must contain a member of the list for $k$ and avoid every member of the list for $k+1$. The proof gives a construction of both lists from $k$ alone.

There are exactly **20 minimal subgraphs** that force a score of at least four. The [edge lists](edges.csv) label these graphs from 1 to 20. To test for a score of exactly four, also apply the exclusion test for five in the proof.

| Edges | Minimal graphs forcing at least four |
| ---: | ---: |
| 5 | 1 |
| 6 | 8 |
| 7 | 4 |
| 8 | 4 |
| 9 | 2 |
| 10 | 1 |

A separate reduction gives a bounded induced subgraph for the fixed-score test on finite graphs. The bounds depend on $k$ and grow quickly.

Run `sh verify.sh` here to regenerate the list for four and check it against direct play. The general construction is proved by induction.

[Question and source](problem.md) · [Written proof](paper.pdf) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
