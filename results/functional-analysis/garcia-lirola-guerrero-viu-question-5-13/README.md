# 89 · García-Lirola–Guerrero-Viu, Question 5.13 - A polyhedral Banach space without optimal tensor representations for all functions

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

The answer is negative for real Banach spaces. A norm on $c_0$ makes every finite-dimensional section polyhedral and gives the unit ball a Cantor set of extreme points. A continuous function on the fair coin space takes distinct values in that set.

Equality in the tensor norm estimate would require almost every value of the function to be one of countably many signed unit vectors. Each of those values has probability zero.

Run **sh verify.sh** with Python 3 to check finite prefixes of the construction. The proof of polyhedrality and the failure of norm attainment use no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
