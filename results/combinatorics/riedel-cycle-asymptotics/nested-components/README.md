# Nested Cycle Partitions

**Original question.** What is the asymptotic mean number of components in a uniform nested cycle partition (OEIS A392471)?

**Source:** [Riedel 2026](https://combinatorialsums.risc.jku.at/papers/ncp-comp2.pdf).

**Result:** Proved: mean components asymptotic to e^(−γ/2)√n.

[Paper](../paper.pdf) · [Replay](../replay.py) · [Lean](../lean/RiedelCycles.lean)

[Shared manuscript, scope and replay](../README.md) · [Research thread #35](https://github.com/sparklesviii23/solved-conjectures/issues/35)

## Follow-up · The two size extremes

[Written proof](extreme-limits.md) · [Exact Node.js replay](verify_extremes.js). The largest whole component and the largest individual cycle have independent Gumbel limits after distinct centering, jointly independent of the Gaussian component count. Independence is asymptotic; the 140 finite enumeration checks verify counts, not the limit proof.
