# 177 · Bilz, question after Theorem 1.1.8 - Endpoint Fourier restriction at every Hausdorff dimension

**Status: Proved**

For every dimension $d\ge1$ and every $0<\alpha<d$, there is a compactly supported probability measure $\mu$ with support of Hausdorff dimension $\alpha$ such that

$$\|\widehat f\|_{L^2(\mu)}\le C\|f\|_{L^{2d/(2d-\alpha)}(\mathbb R^d)}.$$

Thus $q=2$ works at the endpoint. The construction samples a measure on one frequency cube. Averaging over translated cubes and using a Fejér kernel give the estimate at all frequencies. Repetition on widely separated scales gives a measure with the required support dimension.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite identity checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
