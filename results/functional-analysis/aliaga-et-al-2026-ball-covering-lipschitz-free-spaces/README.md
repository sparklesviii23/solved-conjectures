# 117 · Aliaga et al., Questions 1–3 - A nonseparable Banach space whose Lipschitz-free space has the ball-covering property

**Status: Proved**

Take the real space $X=\ell_\infty\oplus_\infty c_0$ with its norm metric. It is nonseparable. Countably many closed balls cover the unit sphere of its Lipschitz-free space, and each ball avoids zero.

The proof uses maxima of finitely many coordinate functions with rational offsets. The null sequence in the second summand supplies a constant term by taking a limit. The resulting tests separate all free-space elements, including those with infinite support.

This answers the question about nonseparable Banach spaces with their norm metrics.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks verify the distances used to force the test functions on finite balls.
