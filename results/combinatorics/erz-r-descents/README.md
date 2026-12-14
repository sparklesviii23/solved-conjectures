# r-descents in two classes of pattern-avoiding permutations

**Status:** Two cases of [Elizalde–Rivera–Zhuang, Problem 4.3](https://arxiv.org/html/2408.15111v2#S4.SS1). The formulas apply to every permutation length and every integer threshold \(r\geq1\) for the pattern sets \(\{123,132\}\) and \(\{132,213\}\).

An \(r\)-descent is a drop greater than \(r\) between adjacent entries. The two classes have the same distribution at \(r=1\), as shown in the source. At \(r=2\) and length four, the counting polynomials are \(6+2t\) and \(5+3t\), respectively.

- [Proof and generating functions](proof.md)
- [Exact replay](verify.py)
- [Update log](UPDATES.md)
- [Research thread #72](https://github.com/sparklesviii23/solved-conjectures/issues/72)

Run the replay with Python 3. No external packages are necessary.

    python3 verify.py

The replay compares the formulas with direct enumeration through length eight. The written proof applies at every length. This entry does not settle the other pattern sets in Problem 4.3 or the separate log-concavity conjecture. No Lean formalization, external review, or priority claim is included.

Repository contribution: sparklesviii.
