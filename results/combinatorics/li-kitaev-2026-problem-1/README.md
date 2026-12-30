# 75 · Counting king permutations that avoid 123 or 321

**Li–Kitaev (2026), Problem 1**

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Check](verify.py)

The generating function counts permutations with no adjacent consecutive values and no decreasing subsequence of length three. Complementing the values gives the count for the increasing pattern.

Let $C(t)$ be the Catalan series with constant term 1. Put $A(x)=C(x/(1+x))$. The number of king permutations of length $n$ that avoid 321 is

$$[x^n]\frac{A(x)}{1+x^2 A(x)}.$$

The count for 123 is the same. The first step contracts runs of consecutive increasing values. The second step splits a permutation at its first pair of consecutive decreasing values.

Run **sh verify.sh** in this folder with Python 3.9 or later. The program checks the published terms through length 10 and counts permutations directly through length 11. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
