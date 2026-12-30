# 220 · Avena et al., Remark E.4 - Mixing of the infinite-speed random walk on a rewired degree-two configuration model

**Status: Proved**

Start at a vertex fixed before the matching is drawn. For each fixed accuracy, the mixing times are bounded in probability uniformly in the number of vertices. In particular, the mixing time divided by $n$ tends to zero in probability.

The expected total variation distance after $t\ge1$ rewirings is at most a constant times $\sqrt{\log(t+1)/t}$. A merger of two cycles reduces the relative entropy of the walk distribution. The proof sums these reductions and uses the distribution of cycle sizes in a uniform matching.

This estimate uses the fixed starting vertex in Remark E.4. A worst starting vertex selected from the observed matching can behave differently.

- [Question, model and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The finite checks concern matching counts, rewiring and averaging.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
