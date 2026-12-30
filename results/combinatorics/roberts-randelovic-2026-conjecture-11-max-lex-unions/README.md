# 325 · Roberts, Conjecture 11 in Ranđelović - Minimum number of unions in max-lex order

**Status: Partially proved**

For each $k\ge1$, the first $m$ sets in max-lex order minimize the number of distinct unions when $m\le\binom{k+3}{3}$. The competing family can use any number of points.

Max-lex order compares the largest elements first. It uses lexicographic order to break ties. The count includes unions of one or more sets.

The proof represents unions by intersections of index sets. An estimate for triangles and a rank bound for alternating forms control the number of generators. The proof includes a finite calculation with integers.

The conjecture is due to I. T. Roberts. Žarko Ranđelović gives it as Conjecture 11 in [Minimizing the Number of Unions](https://doi.org/10.37236/13702). This entry leaves the general case above the stated range open.

## Files and checks

- [Problem, source and scope](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Integer calculation and checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.8 or later. The function `check_bounds` checks the finite inequalities used in the proof. Separate tests compare the count with 3,059 initial segments and check 3,179,516 small families.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
