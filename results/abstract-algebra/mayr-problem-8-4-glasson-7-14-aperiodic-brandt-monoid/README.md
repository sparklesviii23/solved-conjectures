# 282 · Mayr, Problem 8.4 and Glasson, Problem 7.14 - Finite aperiodic semigroups containing the six-element Brandt monoid

**Status: Partially proved**

[Problem and source](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

Every finite aperiodic semigroup that contains the six-element Brandt monoid is non-finitely related. The proof also covers some semigroups with nontrivial subgroups. It gives an explicit sufficient condition on each local monoid.

For any bound on relation arity, the construction gives an operation that agrees with a word on each small list of inputs. A count of letter occurrences in the Brandt monoid rules out a single word for the whole operation. The proof leaves the unrestricted case open.

Run **sh verify.sh** with Python 3 to check the local condition and small instances of the counting argument. External review is pending.
