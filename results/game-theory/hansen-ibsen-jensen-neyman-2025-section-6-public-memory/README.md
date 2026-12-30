# 200 · Hansen, Ibsen-Jensen and Neyman, Section 6 - Uniform and liminf optimality with logarithmic public memory

**Status: Proved**

In every finite two-player zero-sum stochastic game, one strategy gives both guarantees for any positive error tolerance.

- For every sufficiently long horizon, its expected average payoff is at least the game value minus the tolerance.
- The expectation of the lower limit of its average payoffs has the same guarantee.

The opponent can see the current memory state. Through stage $n$, at most $O(\log(n+1))$ states are available on all histories.
The update uses the stage number and fresh randomness.

## Proof

A public integer selects the discount for the current action.
The update changes this integer by at most one.
One estimate controls the value of future play. A second estimate controls the fluctuations of the actual payoffs.

## Files

- [Question and original reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Exact arithmetic checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder.
The checks cover the update inequalities and a discounted game example.
The proof gives the convergence argument.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
