# Affine coupling bounds and reflection lifting

**Pomirleanu Vlad-Andrei · 2 December 2026**

Continue under the hypotheses of [distinct odd quotients](size-nine-odd-packets.md). For an odd packet O, let W be the space of H-characters into F3 trivial on an H point stabilizer, and write d=dim W. If b≥1 sibling pairs couple to O, then a collision requires
`3b−1 ≤ ν₂(|GL(d,3)|) = Σ_(i=1)^d ν₂(3^i−1)`.
In particular d=2 allows at most one pair even when the packet has more than nine points. This does not resolve the unrestricted conjecture.

## Affine orbit bound

The joint character map π:O→F3^d has equal fibers and the image of H is the full translation group. Its fibers are intrinsic, being the common refinement of all three-point quotient partitions. The full coordinate group normalizes H and preserves O, so its quotient action is affine, and its linear image is a 2-group.

Freeze all selections except on the even packets coupled to O. The exterior stabilizer preserves the occupancy weights of π-fibers. A nonidentity translation has cycles of length three; invariant weights would make the selected size (|O|±1)/2 divisible by three, impossible because coupling requires 3∣|O|. Hence the image of this stabilizer injects into the linear 2-group. Its action on coupled triples and labels is determined by this image: each triple has a distinct quotient partition and the fiber-to-label correspondence now determines its label bijection. Each coupled triple has two usable labels. The zero marginals and orientation sign factorization yield exactly 2^(3b−1) configurations of either sign on a nonzero fixed exterior fiber. Each sign is one stabilizer orbit, proving the bound by the formula for the order of the finite general linear group.

## Lifting through nonhomogeneous fibers

For d=2 suppose O has order 9m and the other odd packet O' has order not divisible by nine. Assume gcd(m,|O'|)=1 and constant Seidel blocks between distinct fibers of π. Under these guards this case has no collision.

Only one pair can couple to O, and none to O'. As in the nine-point argument, the stabilizer of the exterior choices induces a quarter turn on the quotient plane. Write g for a lift of that element and R for reflection of the first quotient coordinate. Each point u and its reflection Ru lie in the same quarter-turn orbit. For each u independently, use the restriction of a power of g that sends its fiber to that over Ru. These restrictions glue to a bijection because R permutes the plane. They preserve all chosen vertices as a set and preserve each fiber's internal signed graph. The quotient graph of constant inter-fiber blocks is translation and quarter-turn invariant, and the reflection preserves both nonzero displacement orbits. Thus all edges internal to O are respected without a homogeneity assumption within fibers.

The kernel H₀ of the translation quotient acts transitively on each π-fiber. Every H₀-orbit in O' has size dividing |O'|, since H₀ is normal and H is transitive. Thus blocks from a fixed π-fiber to each such orbit are biregular and constant by coprimality. Each O' column now factors through the quotient plane; the common-period argument in the nine-point proof makes the whole block constant, because 9 does not divide |O'| and the quarter turn preserves no line. Coupled triple columns depend exactly on the two quotient digits. Reflecting the first label, fixing the second, preserves their sibling block (constant by the independent characters) and all their other blocks by isolation and the absence of O' coupling. The resulting full automorphism fixes the exterior selections and orientation but flips one label, contradicting orbit-invariance of the sign.

[Exact local replay](verify_rank_two_fiber_lifting.py) checks the finite affine and group-order facts. The proof does not cover arbitrary inter-fiber transports or noncoprime partner sizes.
