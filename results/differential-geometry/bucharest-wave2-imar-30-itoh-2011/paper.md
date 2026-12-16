# Longitudinal edges of orientable cut locus structures: a partial answer to Question 5.3 of Itoh and Vîlcu

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Itoh and Vîlcu asked whether every orientable cut locus (CL) structure has longitudinal edges, and, if so, how many. We prove that in an orientable CL-structure every switched edge is longitudinal; there are no transversal edges. So the number of longitudinal edges is the number of switched non-bridge edges, which is the size of an edge cut of the cyclic part. For a planar graph drawn in the plane, every orientable CL-structure with $`q\ge1`$ has at least one longitudinal edge, and at least $`\lambda`$ of them if the cyclic part is $`\lambda`$-edge-connected. For a frame whose own rotation system is a one-face orientable embedding, the all-unswitched structure has no switched edge, so the literal answer depends on the frame.

## Definitions

We follow . Let $`G`$ be a finite connected graph with cyclic part $`G_{cp}`$ and first Betti number $`q`$. A *patch* on $`G`$ is a ribbon surface: a disc for each vertex, drawn in the plane (this fixes a cyclic order of the edges at each vertex), and a band for each edge, either untwisted or *switched* (with a half twist). Switching a bridge does not change the patch, so a patch is given by the set $`s\subseteq E'`$ of switched edges, where $`E'`$ is the set of non-bridge edges . A *CL-structure* (or strip) is a patch with exactly one boundary component. The surface of a patch is orientable if and only if every cycle of $`G`$ contains an even number of switched edges. Let $`O(G)`$ and $`N(G)`$ be the numbers of orientable and non-orientable CL-structures.

<div id="lem:toggle" class="lemma">

**Lemma 1** (Toggle lemma). *Let $`C`$ be an orientable CL-structure and $`e`$ any edge. Then the patch obtained from $`C`$ by switching or un-switching $`e`$ is again a CL-structure. If $`e`$ is not a bridge, the new CL-structure is non-orientable.*

</div>

<div class="proof">

*Proof.* Let $`\Sigma`$ be the surface of $`C`$, $`B`$ the band of $`e`$, and $`\Sigma_0=\overline{\Sigma\setminus B}`$. The band is attached to $`\Sigma_0`$ along two arcs $`I,J`$ of $`\partial\Sigma_0`$. For a band attached to a surface along two boundary arcs: (a) if $`I`$ and $`J`$ lie on different boundary circles, the number of circles decreases by one, for either twist; (b) if $`I`$ and $`J`$ lie on the same circle, the number increases by one if the attachment is orientation-compatible, and is unchanged otherwise. $`\Sigma_0`$ is orientable. If $`I,J`$ were on the same circle, then, because $`\Sigma`$ is orientable, case (b) would be orientation-compatible and $`\Sigma`$ would have at least two boundary circles. So $`I,J`$ lie on different circles, and by (a) the band with the other twist gives again one boundary circle. If $`e`$ is not a bridge, it lies on a cycle, whose number of switched edges changes parity. ◻

</div>

## Result

A switched edge $`e`$ of a CL-structure $`C`$ is *longitudinal* if un-switching $`e`$ gives a CL-structure, and *transversal* otherwise \[1, Definition 5.2\].

<div class="conjecture">

**Conjecture 2** (\[1, Question 5.3\]). Do all orientable CL-structures have longitudinal edges? If yes, estimate their number.

</div>

<div class="theorem">

**Theorem 3**. *Let $`C`$ be an orientable CL-structure given by $`s\subseteq E'`$.*

1.  *Every switched edge of $`C`$ is longitudinal.*

2.  *There is a set $`U`$ of vertices with $`s=\delta(U)\cap E'`$, so the number of longitudinal edges is $`|\delta(U)\cap E'|`$.*

3.  *If $`G`$ is planar, the frame is a planar drawing and $`q\ge1`$, then $`s\ne\emptyset`$, so $`C`$ has a longitudinal edge; if $`G_{cp}`$ is $`\lambda`$-edge-connected, $`C`$ has at least $`\lambda`$ longitudinal edges.*

</div>

<div class="proof">

*Proof.* (a) is Lemma <a href="#lem:toggle" data-reference-type="ref" data-reference="lem:toggle">1</a>. (b) Orientability means that $`s`$ is orthogonal to the cycle space, so $`s`$ is the restriction to $`E'`$ of a cut $`\delta(U)`$. (c) With no switched edge, the patch is the planar thickening, which has $`q+1\ge2`$ boundary circles; so $`s\ne\emptyset`$. If $`G_{cp}`$ is $`\lambda`$-edge-connected ($`\lambda\ge2`$), it has no bridge, and the nonempty cut $`s`$ of $`G_{cp}`$ has at least $`\lambda`$ edges. ◻

</div>

Example 5.4 of \[1\] (theta graph, three switched edges, all longitudinal) is case (c) with $`U`$ one vertex.

<div class="remark">

*Remark 4*. If the frame is a drawing whose rotation system is a one-face orientable embedding of $`G`$ (this needs a drawing with crossings, for example of the theta graph), then the all-unswitched patch is an orientable CL-structure without switched edges, hence without longitudinal edges. So without a condition on the frame the answer to the first part is “no” in this degenerate case.

</div>

## References

\[1\]  
J.-I. Itoh and C. Vîlcu, *On the number of cut locus structures on graphs*, arXiv:1103.1764.
