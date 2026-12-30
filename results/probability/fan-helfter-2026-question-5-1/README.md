# 206 · Fan and Helfter, Question 5.1 - Hausdorff order of Wiener small-ball level sets

**Status: Proved**

Suppose that the local order of Wiener measure is $\alpha>2$ at almost every path under a probability law $\mu$. Then the upper Hausdorff order of $\mu$ is at most $1+\alpha/2$. This bound holds for continuous paths in the uniform norm. No extra Hölder condition is necessary.

The proof records when the center of a ball first moves by four times the radius. Independent Brownian increments limit the number of such moves and give a minimum time between them. The rounded times and the directions then give a cover of the set of paths.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks test the time rounding on finite paths. The measure estimate is analytic.
