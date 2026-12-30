# 158 · Bandyopadhyay–Gothwal, Question 3 - The uniform Mazur intersection property does not imply uniform convexifiability

**Status: Disproved**

An equivalent norm on the real space $c_0\oplus_2\ell_2$ has the uniform Mazur intersection property. The space contains a closed copy of $c_0$ and has no equivalent uniformly convex norm.

The construction adds a new Hilbert space at each stage. A separate coordinate for each member of a dense sequence gives small dual slices with a common bound on their height. The changes at later stages preserve this bound within a fixed factor.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Scalar checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the numerical inequalities and the order of the assigned coordinates in finite examples.
