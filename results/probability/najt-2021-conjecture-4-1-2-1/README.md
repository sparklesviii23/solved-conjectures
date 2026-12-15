# 187 · Najt, Conjecture 4.1.2.1 - Largest block of a uniform connected partition of the square grid

**Status: Disproved**

In a uniform connected partition of the $n\times n$ square grid, the expected size of the largest block is $\Theta(\log n)$. The conjecture proposed $\Theta(n)$.

When a block grows from a root, each new vertex has conditional probability at most one half of joining the block. The root block is contained in a subcritical site-percolation cluster under a suitable coupling. A counting argument on disjoint horizontal segments gives a matching lower bound.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exhaustive small-grid checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
