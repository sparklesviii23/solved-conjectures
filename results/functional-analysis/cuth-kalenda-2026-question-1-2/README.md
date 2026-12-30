# 209 · Cúth and Kalenda, Question 1.2 - The 3-Schur property for Lipschitz-free spaces over purely 1-unrectifiable metric spaces

**Status: Proved**

For a complete purely 1-unrectifiable metric space $M$, the real Lipschitz-free space $\mathcal F(M)$ is 3-Schur. This includes spaces that are neither proper nor uniformly discrete.

The proof writes each unit vector with finite support as an average of normalized differences of point evaluations. Outside a compact set, the limiting distribution of distances and function values controls conflicts between the chosen values. On the compact set, locally flat functions handle pairs of points at small distances. The two parts give one function for a subsequence.

- [Question and definitions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The finite checks cover the distance and error inequalities. The proof gives the subsequence and limit arguments.
