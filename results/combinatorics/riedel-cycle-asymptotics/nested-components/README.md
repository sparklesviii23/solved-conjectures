# Nested Cycle Partitions

**Original question.** What is the asymptotic mean number of components in a uniform nested cycle partition (OEIS A392471)?

**Source:** [Riedel 2026](https://combinatorialsums.risc.jku.at/papers/ncp-comp2.pdf).

**Result:** Proved: mean components asymptotic to e^(−γ/2)√n.

[Paper](../paper.pdf) · [Replay](../replay.py) · [Lean](../lean/RiedelCycles.lean)

[Shared manuscript, scope and replay](../README.md) · [Research thread #35](https://github.com/sparklesviii23/solved-conjectures/issues/35)

## Follow-up · The two size extremes

[Written proof](extreme-limits.md) · [Exact Node.js replay](verify_extremes.js). The largest whole component and the largest individual cycle have independent Gumbel limits after distinct centering, jointly independent of the Gaussian component count. Independence is asymptotic; the 140 finite enumeration checks verify counts, not the limit proof.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
