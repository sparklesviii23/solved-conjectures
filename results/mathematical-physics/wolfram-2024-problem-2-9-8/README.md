# 186 · Wolfram, Problem 2.9.8 - An entropy-maximizing dimer flow on a proper face region of a cube

**Status: Proved**

Smooth flux data on the faces of the unit cube give a unique entropy-maximizing flow. In an open tetrahedron of volume $1/48$, it equals the centre of one face of the current octahedron almost everywhere. Elsewhere it takes values strictly inside the octahedron on a set of positive volume.

The proof tests the flux with a function that vanishes outside the tetrahedron. A local replacement gives the face centre. An entropy comparison proves that the maximizer cannot remain on the boundary of the octahedron throughout the cube.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact geometry checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
