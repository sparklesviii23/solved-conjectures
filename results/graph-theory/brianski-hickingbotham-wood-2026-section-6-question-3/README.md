# 263 · Briański, Hickingbotham and Wood, Section 6, Question 3 - Two-coloring graphs of bounded treewidth and girth at least seven

**Status: Proved**

For every fixed treewidth bound, two colors suffice with a uniform bound on the size of each monochromatic component.
The graph must have girth at least seven.
The same result holds for bounded pathwidth.

The procedure completes one monochromatic component at a time.
When a vertex can see both an earlier component and the current component in different colors, it joins the current one.
The tree decomposition limits the number of earlier components that can enter a region.
The girth condition limits their size inside that region.

Proposition 16 in the source gives a counterexample for girth six.
Thus seven is the least uniform threshold for this question.

The conclusion applies to Question 3.
Question 4 allows graphs of unbounded treewidth and needs a separate argument.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite check](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and shasum.
The check tests the procedure on examples. The general bound follows from the proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
