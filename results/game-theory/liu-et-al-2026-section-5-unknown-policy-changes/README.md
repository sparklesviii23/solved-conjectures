# 168 · Liu et al., Section 5 - Empirical Nash-value regret with an unknown number of opponent policy changes

**Status: Proved**

Let $L$ be one plus the number of changes in the opponent’s policy over $K$ episodes. One rule gives $\widetilde O(\sqrt K)$ empirical Nash-value regret without knowing $L$. This follows from the uniform upper bound in [entry 167](../liu-et-al-2026-section-5-empirical-nash-value-regret/README.md).

The lower bound holds for every exact value $1\le L\le K$. A one-state game suffices. Each scheduled change alters the distribution of observable rewards. The example still gives the lower bound if the schedule is known.

The rate concerns regret. The decision rule can require substantial computation.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
