# 91 · Kant–Larsson, Problem 5.21 - When strict option inequalities force a dyadic number

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite check](verify.py)

The answer is yes for short partizan games. If each Left option is less than the game and each Right option is greater, the game has a dyadic value. The proof uses these inequalities only at the starting position.

The argument first uses the Right options to find a dyadic upper bound at the lower end of the game's numerical interval. The corresponding lower bound from the Left options forces equality. The source also gives this question as Conjecture 6.6 in *A number game reconciliation*.

Run **sh verify.sh** with Python 3 to check small games by recursive comparison. The check is separate from the proof. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
