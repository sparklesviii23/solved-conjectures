# 159 · Li–Mazumdar, general binary symmetric channel question - Noisy nonadaptive group testing in O(k log n) tests and decoding time

**Status: Proved**

For a uniform set of $k=\Theta(n^\theta)$ defective items, the design recovers the exact set with probability tending to one. This holds for every fixed $0<\theta<1$ and every fixed independent flip rate below one half. Both the test count and the maximum word-RAM decoding time are $O(k\log n)$.

A separate set of tests checks if a block still contains an unidentified defective item. Each item follows a walk on a graph. A dynamic program searches for a walk supported by the remaining positive tests. Only incomplete blocks need the longer tree search.

The result concerns asymptotic orders. The constants in the construction are large. The decoder has random access to the prepared design and the outcomes. The time to build the design is separate.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Small checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to compare the walk test with direct enumeration and check the queue estimates on small trees.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
