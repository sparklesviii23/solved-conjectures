# 192 · Georgakopoulos, Problem 1.6 - Induced cycles of covering radius at most two in every hypercube

**Status: Proved**

Every hypercube of dimension at least two has an induced cycle within distance two of each vertex. Thus one value of R works in all dimensions.

The construction starts with a cyclic Gray code. It uses four more coordinates to separate edges that could form chords. Two complementary labels give the distance bound.

The check constructs the vertex set in each dimension from 2 through 16. It checks all induced degrees, connectivity, and distances in the full cube.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Construction and checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
