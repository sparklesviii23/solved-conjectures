# 303 · López-Pérez and Rueda Zoca, Question 1 - Renorming spaces without the Radon–Nikodým property so all slices have radius one

**Status: Proved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

Every real Banach space that fails the Radon–Nikodým property admits an equivalent norm with the r-big slice property (r-BSP). In this norm, each slice of the closed unit ball has radius one. The center can lie anywhere in the space. The proof does not require separability.

If the convex point of continuity property (CPCP) holds, small weakly open sets permit a choice of averages on a tree. Each average has infinitely many alternatives. This permits a choice of functionals that are small at a given center and large on descendants. If CPCP fails, the appendix gives the stronger result of [entry 302](../lopez-perez-rueda-zoca-2026-question-2/README.md).

Run `sh verify.sh` here with Python 3. It tests the bounds for finite subtrees with two choices at each index. The test does not verify the infinite construction. Independent review is pending.
