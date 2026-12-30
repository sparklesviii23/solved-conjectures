# 317 · Holroyd–Janson–Wästlund, question after Theorem 1 - Perfectness of minimal Poisson matchings in higher dimensions

**Status: Proved**

Fix a dimension $d\ge 2$ and a finite real exponent $\gamma$. Almost surely, every $\gamma$-minimal matching covers every point. This holds for one Poisson process and for two independent Poisson processes of equal intensity. The matching need not be invariant under translations.

The proof counts points that could remain unmatched. A different matching can serve as evidence for each point. A bound from Pfaffian cofactors and a count in nested cubes show that the expected number of these points in a unit cube is zero.

The proof also covers perfectness for the decreasing lexicographic order on edge lengths. Existence of a matching with that property is a separate question.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.10 or later and `shasum`. The script enumerates possible witnesses on 240 finite examples with eight points inside a square and four outside. It checks the counting bound and the cost inequality for deletion of a pair. The probability argument is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
