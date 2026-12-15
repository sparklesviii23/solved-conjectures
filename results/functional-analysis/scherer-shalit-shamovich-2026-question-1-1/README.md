# 183 · Scherer, Shalit and Shamovich, Question 1.1 - Operator tuple spectral radii determine all matrix norms

**Status: Proved**

If two operator space structures on $\mathbb C^d$ give the same spectral radius for every tuple of bounded operators, the identity between the spaces is completely isometric.

For each matrix tuple, the proof constructs a direct sum of finite shifts. At every power, one block contains a tensor power of the original matrix over the operator space. This recovers the matrix norm. The direct sum acts on a separable infinite-dimensional Hilbert space.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite tensor checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
