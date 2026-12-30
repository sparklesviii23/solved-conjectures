# 234 · Duzi et al., Question 5.12 - A scattered subspace of the binary tree end space that no subgraph realizes

**Status: Disproved**

Both questions have a negative answer. Let $G$ be the rooted binary tree. Take the all-zero end and all ends with exactly two ones. This countable space has one nonisolated point.

Every neighborhood of that point contains a closed infinite discrete subspace. Thus the space is not locally compact. Every subgraph of $G$ is a locally finite forest. Each end of that forest has a compact open neighborhood.

The obstruction applies to arbitrary subgraphs, including induced subgraphs. It concerns realization inside the specified tree.

Run `sh verify.sh` here to check finite examples of the prefix calculations. The [written proof](paper.pdf) gives the topological argument for all depths.

[Question and source](problem.md) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)
