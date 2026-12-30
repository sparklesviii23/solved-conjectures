# 279 · Kittle and Kogler, Conjecture 1.3 - Singular self-similar measures above the random walk entropy threshold

**Status: Disproved**

[Problem and sources](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Arithmetic checks](verify.py)

Four maps $x\mapsto(x+a+\alpha b)/3$, with $a,b\in\{0,1\}$, give a counterexample in dimension one. The proof specifies $\alpha$ by a sparse ternary series. Every word gives a distinct similarity. The random walk entropy is $\log 4$, and the absolute value of the mean log scale is $\log 3$.

The stationary law is singular. Long averages of complex exponentials distinguish it from Lebesgue measure on the unit interval. The same parameter gives examples with arbitrarily large entropy ratios. The construction uses very close distinct compositions. Theorems with additional separation hypotheses have a different scope.

Run **sh verify.sh** with Python 3 to check finite word counts and bounds used in the proof. The singularity argument is analytic. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
