# 201 · Tang and Zhang, Section 5 - Pairwise negative correlation for connected spanning subgraphs of the complete graph

**Status: Proved**

Select a connected spanning subgraph of $K_n$ uniformly from those with exactly $n+k$ edges.
For any two distinct edges, the probability that both occur is at most the product of their individual probabilities.
The result holds for every $n\ge3$ and every feasible $k\ge0$.

## Proof

Fix two vertices. For each other vertex, record how many edges join it to this pair.
Connectivity excludes some choices of endpoints. Counting the excluded choices bounds the difference between adjacent and disjoint edge probabilities.

The proof then counts vertex pairs at distance at most two.
The number of edges must be fixed in this argument.

## Files

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Enumeration](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder.
The program checks all eligible labeled graphs through six vertices and the numerical inequalities through 200 vertices.
