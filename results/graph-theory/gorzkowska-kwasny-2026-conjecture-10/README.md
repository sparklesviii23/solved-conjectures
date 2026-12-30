# 197 · Gorzkowska and Kwaśny, Conjecture 10 - Distinguishing adjacent vertices by ordering properly colored edges

**Status: Proved**

For a fixed proper edge coloring of a connected simple graph, the only obstructions are a single edge and a cycle with two alternating colors. Every other case has a total edge order that gives different color sequences at adjacent vertices.

The construction removes a color class and orders the remaining components. It then inserts the removed edges. On certain cycles, one selected vertex receives its new edge between the two cycle edges. A final step orders paths of degree-two vertices.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Order construction and checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
