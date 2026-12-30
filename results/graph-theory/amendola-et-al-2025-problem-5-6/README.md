# 101 · Améndola et al., Problem 5.6 - Equivalence of simple graphical continuous Lyapunov models with cycles

**Status: Solved**

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact examples](verify.py)

Two graphs give the same model precisely when they have the same skeleton and pass a finite polynomial test. The test uses only the labeled graphs. It works for directed cycles and every fixed positive diagonal noise matrix.

For $n$ vertices, let $N=n(n+1)/2$. The recurrence checks homogeneous terms through degree $N(N-1)+1$. A nonzero coefficient certifies different models. An alternative randomized test has polynomial bit complexity and one-sided error. The paper does not give a deterministic polynomial-time bound.

Run **sh verify.sh** with Python 3 to check examples with exact rational arithmetic. The comparisons in the script use specified substitutions. The proof explains how to check the full polynomial identities. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
