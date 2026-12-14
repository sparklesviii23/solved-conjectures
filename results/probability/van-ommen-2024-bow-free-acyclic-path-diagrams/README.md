# 126 · Van Ommen, Section 6 - A graphical criterion for algebraic equivalence of bow-free acyclic path diagrams

**Status: Proved**

Two diagrams have the same polynomial covariance constraints exactly when they have the same skeleton and pass a signed count of trek systems. The test uses a tree for each missing edge in one diagram. It assigns paths from the other diagram to the edges of the tree.

At each tree node, the paths on that side must be disjoint. Systems with the same edge and top counts must occur equally often with each sign. The paper gives the full rule and proves why the cancellation works.

This is a finite graphical criterion. The trees can be exponentially large. The result concerns Zariski closures and makes no claim about equality at exceptional covariance matrices.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Enumeration checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks compare the path rule with the three-vertex collider classification.
