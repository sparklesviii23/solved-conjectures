# 157 · Bíma, Question 3.6.4 - Intersections of closed spans in Lipschitz free p-spaces

**Status: Proved**

In a complete pointed metric space, the intersection of the ambient closed spans of closed sets is the closed span of their intersection. The result holds for every $0<p<1$ and includes families that are not nested.

The proof approximates a vector by successive scalar cutoffs. The supports at each step have finite covers with radii tending to zero. Completeness gives a compact set of possible limits. A quotient estimate then removes the part outside the common closed set.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the scalar inequalities used for the quotient estimate on finite metrics. The argument for infinite intersections is in the proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
