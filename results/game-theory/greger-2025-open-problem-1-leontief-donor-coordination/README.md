# 171 · Greger, Open Problem 1 - Individual strategyproofness characterizes the Nash rule for Leontief donor coordination

**Status: Proved**

For ordinary Leontief utilities, the Nash rule is the unique individually strategyproof, U-continuous rule that always selects a core allocation.

The proof fixes the contributions. It considers the smallest set of positive reports that could give a different allocation. It then follows the agents with the lowest utility ratios relative to the Nash rule. A persistent shortfall would let these agents use their own contributions to improve every member’s utility. This would contradict the core condition.

The argument permits weights that approach zero. It uses continuity of allocations derived from the stated condition on utilities.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational examples](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
