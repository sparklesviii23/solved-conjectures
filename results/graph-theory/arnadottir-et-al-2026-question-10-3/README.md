# 137 · Árnadóttir et al., Question 10.3 - Which regular Cayley incidence graphs are not Cayley graphs?

**Status: Proved**

A point and one cell through it suffice to specify a test. Keep the point permutations that preserve the block family. For each other point of the cell, choose one such permutation that sends the base point to that point.

The graph fails to be Cayley exactly when every choice fails at least one of three tests. These check the action on points, the inverse images of one cell and the relations among the chosen permutations under a cell involution.

The test allows a different group and a group extension that does not split. For finite input the criterion gives an exhaustive algorithm. Its cost can be large.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Three examples](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The examples include the order-21 group from Example 6.12 and a nine-point example where the original translations have several block orbits.
