# r-descents for all pairs of length-three patterns

**Status:** Exact distributions for all 15 unordered pairs of distinct length-three forbidden patterns in [Elizalde–Rivera–Zhuang, Problem 4.3](https://arxiv.org/html/2408.15111v2#S4.SS1). The formulas apply at every permutation length and every integer threshold \(r\ge0\).

An \(r\)-descent is a drop greater than \(r\) between adjacent entries. For example, at threshold two and length four, the two classes in the first release have polynomials \(6+2t\) and \(5+3t\).

- [Classification and proofs for all pairs](all-pairs.md)
- [First two cases and generating functions](proof.md)
- [Exact replay for all pairs](verify_all.py)
- [Update log](UPDATES.md)
- [Research thread #72](https://github.com/sparklesviii23/solved-conjectures/issues/72)

Run `python3 verify_all.py` with Python 3. No external packages are necessary. The replay compares 825 distributions through length nine. The written proof applies at every length.

The general problem includes other pattern sets. This entry does not settle those sets or the separate log-concavity conjecture. No Lean formalization, external review, or priority claim is included.

Repository contribution: sparklesviii.
