# 171 · Greger, Open Problem 1 - Individual strategyproofness characterizes the Nash rule for Leontief donor coordination

**Status: Proved**

For ordinary Leontief utilities, the Nash rule is the unique individually strategyproof, U-continuous rule that always selects a core allocation.

The proof fixes the contributions. It considers the smallest set of positive reports that could give a different allocation. It then follows the agents with the lowest utility ratios relative to the Nash rule. A persistent shortfall would let these agents use their own contributions to improve every member’s utility. This would contradict the core condition.

The argument permits weights that approach zero. It uses continuity of allocations derived from the stated condition on utilities.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational examples](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
