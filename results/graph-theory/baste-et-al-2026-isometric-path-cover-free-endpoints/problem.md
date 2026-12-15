# Isometric Path Cover without terminals

Given a finite unweighted simple graph $G$ on $n$ vertices and an integer $k\ge0$, determine whether at most $k$ shortest paths of $G$ cover all its vertices. The paths may overlap. The input specifies no endpoints.

Is there an algorithm with running time $f(k)n^{O(1)}$ for a computable function $f$? The exponent of $n$ must be independent of $k$.

Source V1361. Julien Baste, Lucas De Meyer, Ugo Giocanti, Etienne Objois and Timothé Picavet, [A Polynomial Bound on the Pathwidth of Graphs Edge-Coverable by k Shortest Paths](https://doi.org/10.4230/LIPIcs.STACS.2026.10), Section 1, algorithmic motivations. The question concerns the vertex cover problem with free endpoints.
