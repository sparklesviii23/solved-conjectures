# 210 · Albiac et al., Question 6.3 - The strong Schur p-property of Lipschitz free p-spaces over metric spaces

**Status: Proved**

The answer to Question 6.3 is **no** for every $0<p\le 1$. For an ordinary metric space, the Schur $p$-property of its real Lipschitz free $p$-space implies the strong Schur $p$-property.

For $0<p<1$ the proof gives the strong property for every metric space. It separates the contribution of a fixed number of moving points from that of short pairs and small coefficients. A bound for finite sets keeps the constants independent of the number of points. The endpoint $p=1$ uses the [companion proof for Cúth and Kalenda, Question 1.2](../cuth-kalenda-2026-question-1-2/paper.pdf).

Two consequences apply when $0<p<1$.

- **Question 6.1** has a positive answer. The free $p$-space of the interval $[0,1]$ has the strong Schur $p$-property.
- **Question 6.2** has a negative answer. The Banach envelope of this example is $L_1[0,1]$, which fails the Schur property.

The base distance must satisfy the ordinary triangle inequality. The proof does not cover arbitrary $p$-metrics.

## Files

- [Questions and definitions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite tests](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The tests enumerate trees for finite transport costs at $p=1/2$ and check the lower bounds with rational arithmetic. The subsequence argument is in the proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
