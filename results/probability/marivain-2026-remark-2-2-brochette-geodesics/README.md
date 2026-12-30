# 276 · Maxime Marivain, Remark 2.2 - Geodesics in explosive Brochette first-passage percolation

**Status: Disproved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Checks](verify.py)

The assertion that every pair has a finite geodesic fails in general. Give each lattice line one independent uniform mark $U$ and charge $U^{1000}$ per edge on that line. In every fixed dimension $d\ge 2^{8300}$, the probability of a geodesic from the origin to $(m,\ldots,m)$ tends to zero as $m$ tends to infinity. The dimension bound is large and no sharp threshold is claimed.

The proof follows the vertices reached before the cost of escape to infinity. Two distant searches can approach the sum of their escape costs. With high probability their reached vertices stay too far apart for a finite path to attain that sum or improve it.

In dimension two, all pairs have finite geodesics almost surely when $F(t)\sim ct^\beta$ at zero with $c,\beta>0$. The planar proof uses rectangles with low passage times on their sides.

Run **sh verify.sh** with Python 3 to check the arithmetic and compare two distance calculations on 729 small grids. These checks do not verify the infinite probability argument. External review is pending.
