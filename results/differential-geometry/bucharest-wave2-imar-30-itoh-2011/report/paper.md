# An orientable cut-locus strip on which no edge can be switched

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-wave2-imar-30-itoh-2011/report) · Proposed counterexample

## Abstract

The cut locus of the origin on the flat square torus consists of two loops meeting at one vertex. A regular neighborhood is orientable and has one boundary component. Each band is two-sided, and a reversal of the vertex orientation affects its two attachments together. Thus the number of longitudinal edges is zero under every choice of local disk orientation. This disproves the proposed positive lower bound.

## Introduction

### The problem

On a flat square torus, the cut locus of a point consists of two loops meeting at one vertex. Both loops have untwisted neighborhoods. Changing the local orientation at the vertex affects both ends of each loop together, so the example has no longitudinal edge.

### Method

A loop band has both of its attachments on the same vertex disk. Reversing the orientation of that disk reverses both attachments. This makes the sign of a loop independent of the local choice of orientation.

## Question and decisive example

[Itoh–Vîlcu, arXiv:1103.1764, pp. 1, 5–7 and 9, Definition 5.2 and Question 5.3](https://arxiv.org/pdf/1103.1764) explicitly allow loops, multiple edges and vertices of degree greater than three. Their planar representation allows overlaps. A longitudinal edge is required first to be switched, and then to give a strip upon removing its switch. Count on the cyclic part, omitting bridges as in §3.

**No, even under every possible choice of local disk orientations.** Use the flat square torus \(\mathbb R^2/\mathbb Z^2\) and its origin. Nearest lattice representatives are unique on the open centered unit square. Its boundary projects to the two circles \(x=1/2\) and \(y=1/2\) modulo one, exactly the cut locus by straight-line minimization. Their unique crossing is a vertex of degree four. Thus the graph is a bouquet of **two loops on one vertex**. Removing a small open disk about the origin leaves an orientable one-boundary strip on that graph, by radial retraction of the punctured square to its perimeter.

Both loops are two-sided. A switched loop band together with an arc inside its vertex disk joining its attachments would instead have a one-sided core, impossible in an orientable surface. Reversing the local disk frame reverses the two attachments together, leaving both loop signs unchanged. Thus the strip has **zero longitudinal edges**. Combinatorially, attach two untwisted bands at the four intervals in alternating order \(a,b,a',b'\). The face permutation \((a\,b\,a'\,b')(a\,a')(b\,b')\) is a single four-cycle. This confirms the claim without any dependence on a drawing of the torus. An extra requirement that the all-untwisted reference patch be planar would forbid this example and is absent from the source.

## Exact count and sharp bounds

Every switched band of an orientable one-boundary strip is longitudinal. Orient the boundary. Its two passages along the band are oppositely directed because they are sides of the same oriented rectangle. Removing the two passages leaves a path joining the two corners at one end and a path joining the two corners at the other. Either of the two matchings across the band produces one circle. In particular removing a switch gives a strip.

Give each vertex disk the orientation induced by the surface. In these coherent frames every band is untwisted. For the recorded frames let \(U\) be the disks oriented oppositely to the coherent ones. A band has a switch iff exactly one end is in \(U\). This proves the exact count
\[
             \ell=|\delta(U)\setminus\{\text{bridges}\}|.
\]
If bridges are recorded and included in the count instead, use \(|\delta(U)|\). Varying the recorded frames realizes all these cut sizes on the same underlying strip, with the recorded cyclic order reversed at the changed disks. For the bouquet the cut is empty in every case.

For a fixed positive cycle rank \(q=m-n+1\), the sharp universal bounds with the source's cyclic-part convention are
\[
                       0\le \ell\le 3q-3 .
\]
Indeed \(q=2g\) for an orientable one-boundary strip of genus \(g\). On the cyclic part all degrees are at least three, so \(2m\ge3n\) gives \(m\le3q-3\). The lower bound is attained for each \(g\ge1\) by a bouquet of \(2g\) untwisted loops, attaching each successive pair at four consecutive intervals in alternating order. Each such pair preserves one boundary, since its first band splits the boundary and its second reconnects the components.

Here is an explicit family for the upper bound. Let \(d=q-1\) be odd. Use the cycle on \(0,\ldots,2d-1\) with opposite vertices additionally joined by a perfect matching. For \(d=1\) use the two-edge cycle and the third parallel matching edge. This is cubic, bipartite by parity, and bridgeless. Remove the consecutive cycle path \(0,1,\ldots,d+1\), taking indices modulo \(2d\) at \(d=1\). The remaining cycle path has vertices \(d+1,\ldots,2d-1,0\) (just 0 when \(d=1\)), and the matching joins each of \(1,\ldots,d\) to a unique vertex there. Thus the remaining edges give a spanning tree.

Thicken that tree to an oriented disk and restore the removed \(q\) edges in consecutive pairs. The first band of a pair is attached orientably so that it splits the boundary into two. At its endpoint shared with the second edge, the disk now has available boundary arcs on both components. Choose the attachment of the second edge there on the component opposite its other attachment, so an orientable band merges them. This also handles two parallel edges for \(d=1\). Induction gives an orientable one-boundary strip. Reverse the recorded frames on one bipartition class. Every one of its \(3d\) edges is now switched and longitudinal. These bounds concern the full source class and allow the reference rotations to vary.

## Why a planar test can give a different answer

More generally, hold the recorded vertex rotations fixed and let the all-untwisted reference patch have \(f>1\) boundary components. Form the graph on these components with one dual edge across each switched band, connecting its two originally incident components. The dual graph must be connected, since a changed pairing can only connect arcs belonging to components it joins. Each original boundary has surviving corner arcs. Moreover each vertex has even degree, since every closed boundary walk crosses the cut \(\delta(U)\) an even number of times. Bridge switches contribute only dual loops, whose deletion preserves both properties. Thus \(\ell\ge f\). For a planar reference, \(f=q+1\). This conditional bound is sharp there. Use two disks joined by \(q+1\) parallel bands in planar order and switch all the bands. Reversing one disk gives an untwisted presentation with the same cyclic order at both ends. Two steps of the face permutation advance by two positions modulo the odd number \(q+1\), giving one boundary.

The failed inference was to use the planar Euler count for all drawing conventions. The single-vertex example does not need such a count.

Multiply the two permutations above from right to left. The question is settled negatively under its stated scope. A separate extension would optimize the count subject to a specified fixed rotation at each vertex.

## References and supporting material

Jin-ichi Itoh, Costin Vîlcu, *On the number of cut locus structures on graphs* (2011), [arXiv:1103.1764](https://arxiv.org/abs/1103.1764).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
