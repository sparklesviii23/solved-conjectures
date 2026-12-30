# 241 · Stelzer and Yong, Conjecture 5.8 - Noninteger eigenvalues of the Robinson–Schensted–Knuth operator

**Status: Proved**

Every reduced nontriangular weight pair has an RSK eigenvalue outside the integers. This also answers Stelzer’s Conjecture 6.62. The [problem file](problem.md) gives both references and the convention for ordering the weights.

The [written proof](paper.pdf) uses an invariant subspace obtained by shortening both weights. This leaves two rows or a three-row case in which the third letter occurs once. If all eigenvalues were integers, the traces of the second and fourth powers would both equal the dimension. The reduced cases violate at least one of these equalities.

The proof uses an integer calculation for one three-row family. It divides the possible weights into regions and checks polynomial coefficients on each region. The [Python verifier](verify.py) and [C++ walk enumeration](walks.cpp) are part of the proof. A separate check on 358 examples uses direct row insertion and expansion of minors.

Run `sh verify.sh` here with Python 3.10 or later and a C++17 compiler. The verifier uses the standard libraries. It compiles the helper in a temporary directory.

[Problem and sources](problem.md) · [LaTeX](paper.tex) · [Verification output](verification.txt)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
