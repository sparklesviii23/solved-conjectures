# 100 · Broadrick et al., Section 6 - Separating Hamming-weight and virtual-evidence marginalization

**Status: Solved**

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

With exact binary rational input and output, PVM is a strict subset of PHM. The examples are probability distributions. Every Hamming-weight query, including any partial assignment, reduces to a binomial coefficient and at most two additional terms.

* In one family, a virtual-evidence query with short inputs has an answer of superpolynomial bit length. This separation needs no complexity conjecture.
* In a second family, all answers have polynomial bit length. Virtual evidence recovers the number of satisfying assignments of a Boolean formula. This gives a separation for short answers under the assumption that FP differs from #P.

Run **sh verify.sh** with Python 3 to check the local sums, the list bound and small harmonic denominators. External review is pending. No claim of priority is made.
