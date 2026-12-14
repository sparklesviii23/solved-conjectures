# 93 · Hellerstein et al., Section 5 - An order n/log n adaptivity gap for monotone DNF

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

The answer is yes for independent fair bits and unit test costs. There are monotone DNF formulas on $n$ relevant variables with $n^{1+o(1)}$ terms. An adaptive policy has expected cost $O(\log n)$. Every fixed order has expected cost $\Omega(n)$.

The first group of bits selects a set of possible terms. An adaptive policy can test one such set directly. For a fixed order, a short prefix usually misses an entire group of variables in each candidate. The proof chooses the formula so that this holds for all short prefixes at once.

Run **sh verify.sh** with Python 3 to check the expansion and a small example. The asymptotic existence argument is in the proof. External review is pending.
