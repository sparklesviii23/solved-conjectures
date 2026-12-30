# 170 · Saha, Koren and Mansour, Section 5 - Sharp comparison complexity for dueling convex optimization with general preferences

**Status: Proved**

For fixed dimension and fixed class constants, the worst-case number of comparisons to return an $\varepsilon$-optimal point with probability at least $1-\delta$ has order

$$\varepsilon^{-2p}\log(1/\delta).$$

Here $p$ is the exponent in the local derivative bound for the unknown preference function. A short segment supplies two reference comparisons at each scale. A grid of feasible points then gives a smaller search region. The algorithm retains an explicit candidate and compares it with the original center before it returns a point.

The grid can be large in high dimensions. The lower bound allows queries outside the domain under the smoothness assumption in Section 2.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
