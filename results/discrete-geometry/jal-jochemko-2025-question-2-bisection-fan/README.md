# 299 · Jal and Jochemko, Question 2 - Bisection fans in dimension three and a counterexample in dimension five

**Status: Disproved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact check](verify.py)

Does every centrally symmetric polytope admit a bisection fan? A bisection fan would group generic directions according to which labelled cells of the bisector are present.

The general answer is no. A polytope in dimension five has 16 facets. Two directions have the same 51 ordered facet pairs. Their midpoint has 53. All three patterns are stable under small changes to the directions. This violates convexity of the interior of a maximal cone.

The first version of the question asks about dimension three. The second theorem proves existence in that case. The argument leaves dimension four undecided.

Run `sh verify.sh` here with Python 3. The check uses integer arithmetic to verify the certificates in the proof. A separate enumeration checks all 8,008 choices of six active inequalities. The proof in dimension three uses no computed values. Independent review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
