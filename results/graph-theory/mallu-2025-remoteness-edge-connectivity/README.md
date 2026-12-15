# 240 · Mallu, Conclusion p. 136 - Maximum remoteness of edge-connected graphs with given order and size

**Status: Proved**

An exact recurrence gives the largest possible remoteness and the sizes of the distance layers of an extremal graph. It applies to every edge connectivity threshold $\lambda\ge 4$ in the [question](problem.md).

For a graph of order $n$ and size at least $m$, the recurrence uses $O(n^4(m+1))$ arithmetic operations. Make each layer a clique. Join every vertex to every vertex in the next layer. Two local tests on the layer sizes ensure that every cut has at least $\lambda$ edges.

For example, with 24 vertices, at least 80 edges and edge connectivity at least 5, the maximum is $97/23$. One extremal graph has layers of sizes $1,5,2,3,2,3,2,4,2$.

The [proof](paper.pdf) also gives an exact recurrence for a prescribed number of edges. That version uses the edge-connected detachment theorem of Nash-Williams.

Run `sh verify.sh` here to check both recurrences against direct cut and distance computations on small graphs.

[Problem and source](problem.md) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)
