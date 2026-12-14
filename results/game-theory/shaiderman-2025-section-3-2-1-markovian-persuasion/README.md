# 108 · Shaiderman, Section 3.2.1 - Equality of the two Markovian persuasion values

**Status: Proved**

The two values cannot first become equal at an interior discount. Equality at one discount below one implies equality at every discount below one.

The criterion uses only the sender payoff. At each belief, compare the payoff with the expected payoff from revealing the current state. If revelation gives at least as much at every belief, it is optimal for all priors. Otherwise the value gap is strictly positive at every discount below one.

The proof also gives a sharp lower bound for the gap in terms of the one-stage persuasion problem.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact examples](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The check covers two-state chains whose next state has the same law from either state.
