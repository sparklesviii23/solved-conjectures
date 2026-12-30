# 99 · Chen–Liu–Liu–Wang, Conjecture 9.1 - Quantile mixtures and aggregation sets for decreasing densities

**Status: Disproved**

[Conjecture](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

Averaging two quantile functions can remove an attainable law of the sum. The example uses strictly decreasing densities on bounded intervals. It also refutes the three weaker assertions in Section 9 of *Ordering and Inequalities for Mixtures on Risk Aggregation*.

Before averaging, a coupling keeps the sum close to an integer. After averaging, each marginal puts more than half of its mass in a set of fractional parts that forces the sum away from every integer with positive probability.

Run **sh verify.sh** with Python 3 to check the interval lengths and separation bounds. External review is pending. No claim of priority is made.
