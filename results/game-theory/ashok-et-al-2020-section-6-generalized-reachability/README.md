# 227 · Ashok et al., Section 6 - Undecidability of exact generalized reachability in stopping stochastic games

**Status: Proved**

Exact threshold feasibility is undecidable. The construction uses eleven absorbing outcomes. Each target is one outcome and each threshold is $1/11$. Under every pair of strategies the game reaches an outcome with probability one.

A finite graph encodes successive configurations of a machine as two streams of symbols. The two streams can agree forever exactly when the machine runs forever. In the game, the thresholds require a uniform outcome distribution. Five coordinates record the two stream values, their squares and their product. This makes it possible to test the squared difference even when a strategy mixes several choices.

The result concerns exact thresholds. It is consistent with approximation to any specified positive error.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact arithmetic checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks include a mixture with opposite errors and an equal pair of streams with different word lengths.
