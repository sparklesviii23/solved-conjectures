# 129 · Jal, Question 3.1.2 - A non-real-rooted non-nesting rook polynomial on a 332/1-avoiding skew shape

**Status: Disproved**

The board with outer partition $(12,12,8,6,6,6,6,2,2,2,2)$ and inner partition $(2,2,2)$ avoids $(3,3,2)/(1)$. Its non-nesting rook polynomial $P$ has degree nine. At $t=-3/2$ it satisfies

$$P'(t)^2-P(t)P''(t)=-21991921/256<0.$$

This excludes real-rootedness. The certificate uses rational arithmetic.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact enumeration](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks test every three-row and three-column subboard and compute the polynomial by two methods.
