# 109 · Améndola et al., Problem 5.5 - Conditional independence in unit-variance continuous Lyapunov models

**Status: Proved**

A recursive graph test characterizes all conditional independences that hold throughout the unit-variance model. The test uses the directed edges and the equality pattern of the diagonal noise entries. It keeps the noise matrix fixed.

Universal conditional independence implies d-separation. The converse fails. On the fork $1\to 2$ and $1\to 3$, conditioning on 1 can leave 2 and 3 dependent. On the chain $1\to 2\to 3$, conditioning on 2 separates 1 and 3 throughout the model exactly when the first two noise entries agree.

## Use the graph test

The first section of the [proof](paper.pdf) gives the rule. In [verify.py](verify.py), number the vertices in topological order from zero. Give the strict parent sets and half the diagonal noise entries to `graph_rule`. A true result means that dependence is possible.

```python
from verify import graph_rule

chain = graph_rule([set(), {0}, {1}], [1, 1, 1])
fork = graph_rule([set(), {0}, {0}], [1, 1, 1])
assert not chain(0, 2, frozenset({1}))
assert fork(1, 2, frozenset({0}))
```

[Problem and source](problem.md) · [LaTeX source](paper.tex) · [Recorded output](verification.txt)

Run **sh verify.sh**. The modular checks compare the graph predictions with 318,496 evaluations of conditional covariances. The written proof establishes the criterion for real Gaussian models.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
