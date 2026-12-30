# 264 · Ma, Question 3 - A counterexample to the Peskine–Szpiro dimension inequality when both modules have finite projective dimension

**Status: Disproved**

The answer to Linquan Ma’s Question 3 is negative.
There is a commutative Noetherian complete local ring $R$ and two nonzero finite $R$-modules $M,N$ with the following properties.

| Quantity | Value |
|---|---:|
| Dimension of $R$ | 5 |
| Dimension of $M$ | 3 |
| Dimension of $N$ | 3 |
| Projective dimension of each module over $R$ | 3 |
| Dimension of $M\otimes_R N$ | 0 |

The tensor product has finite length. The sum of the module dimensions is six.

The construction uses the finite length module of Dutta, Hochster and McLaughlin in dual form.
It also uses Ma’s method of gluing free resolutions.
Two copies of the same ring map to a common quotient.
On one copy the first module has dimension three and the second has dimension two.
On the other copy their roles are reversed.
The two supports meet only at the closed point on each copy.

## Files

- [Question, scope and references](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact calculation](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and shasum.
The calculation checks the module actions and the matrix ranks over the field with two elements.
The paper proves the statements about resolutions, supports and dimensions.
The script does not check the entire proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
