# 133 · Nabergall, Conjecture 8.10 - Bipartite chord diagrams with one terminal chord and Baxter numbers

**Status: Proved**

For $m\ge2$, the number of chord diagrams of size $m$ with a bipartite intersection graph and exactly one terminal chord is the Baxter number of index $m-1$.

Two-coloring the chords gives a rooted planar map with a spanning tree. Deletion and contraction of the root edge count the trees with one terminal chord. The result is twice a count of bipolar orientations. Each diagram has exactly two colorings, so these factors cancel.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Enumeration checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use a two-color stack recurrence and an independent enumeration of small uncolored diagrams.
