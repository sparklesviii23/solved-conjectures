# 207 · Davies, Open problem 8.1 - Nonunique factorisation of Left dead ends in misère games

**Status: Disproved**

A Left dead end of birthday 11 has two different factorisations into atoms. With the notation in the proof, $A+B=C+D$. The four atoms have different pairs of shortest and longest run lengths.

A move in $A$ gives each option of $C+D$. Every extra move in $B$ gives an option that Right can discard. The proof uses the remaining options to exclude all nontrivial splits of the four factors.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Recursive comparisons](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The check compares both sums before removal of dominated options. It also tests all 16 forms through day 3 for each possible residual factor of $C$ and $D$.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
