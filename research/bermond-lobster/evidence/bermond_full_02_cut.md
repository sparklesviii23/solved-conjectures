# Stretching one prescribed edge of any tree with arbitrary direct demands

Cloud working proof 14 December 2026. Internal candidate. No priority claim. Dependencies: only the elementary alternating-completion lemma 02_completion and the elementary ordinary +4r insertion (02_surgery §3, case 1). The latter is also recalled below. No asymptotic matching input.

**Theorem.** Let T be any tree of order d≥2, with one specified edge uv. Add any number of new pendant leaves at each old vertex, and replace uv by a path of length g (edges). If g≥C₀d⁸ for an absolute constant C₀, the resulting tree is graceful. The bound is independent of all the pendant-leaf multiplicities.

This is a sufficient condition; the proof needs a long path and does not show that the path can be contracted. The more precise output is a bounded seed in every residue class of g modulo four, whose old vertices, and an edge on the new path, are all at bounded depth from the same end of the ordinary label interval, irrespective of the number of new leaves. No labeling of T is assumed at the start.

## 1. Overview and the completion rule

Write the prescribed leaf multiplicities as d_v. We first reserve one actual pendant leaf. If all demands were zero, use a leaf of T outside {u,v} instead, deleting it and counting it as one unit of demand at its parent. Such a leaf exists when d≥3; a tree with no such leaf would be a path with both endpoints adjacent. For d=2 and zero demands the desired tree is a path, with the alternating-extremes graceful labeling. Below d denotes the original order bound even after this optional deletion.

We use the following rule from 02_completion. Give each color distinct nonnegative ranks, each rank receiving either one or two tips. The tips are paired into path components, with doubles paired to themselves. If there are s tips of each color and the total of their ranks with multiplicity is s(s−1)/2, we can close a single cycle by cross-color joins of sums 0,…,s−1, provided a first join of sum s−1 is available between distinct components (or s=1). Prescribed endpoints of a desired path are paired fictitiously; deleting that fictitious connection after closure gives one path. In particular, two same-color endpoints with all other vertices doubled always allow the first join.

We construct an ordinary labeling first without most of the requested leaves. Its central part will be a three-component forest. Two connecting paths outside the central part will create two cuts for inserting arbitrary batches of leaves. All labels and differences in what follows are ordinary unless explicitly expressed as ranks.

## 2. Compressing the leaf requests

Remove uv. Give all old vertices distinct integer offsets λ_v, with all surviving old edge differences distinct and at least 8, using offsets of size O(d). For example, assign in parent-first order in the two components, taking a free value from 0,…,3d avoiding each previous difference to the one parent if present (at most two values forbidden per old edge). Then multiply all values by 8.

Temporarily remove the one reserved leaf from the demands. When the remaining total is nonzero take the weighted mean μ of the offsets with those demands and put c=floor μ. Ensure neither c−1 nor c+1 occurs among the old offsets. To do so, reflect all offsets about half their maximum if needed so a closest offset is ≤μ. If its distance below μ is in [1,2), double every offset. With the mean and c recomputed these operations suffice: the closest lower offset now has distance <1 or ≥2, and every other offset has distance ≥4 by spacing. If no demand remains take c three greater than the maximum old offset.

All but O(d²) demands can be partitioned into blocks of integer means c and c+1 with the following property. Within such a block of size l and mean k, its owners can be assigned to positions i=0,…,l−1 so
   i ↦ i+k−λ_owner(i)
permutes those positions. A singleton of the right mean works. For offsets x<y with x≤k≤y, use y−k copies of x and then k−x copies of y. This is rotation by k−x modulo y−x on a block of that length.

For completeness, when demands remain, pair units of deficit (μ−x)d_x on the left of μ with units of surplus (y−μ)d_y on the right. At each pairing take mass t equal to the smaller available amount, exhausting at least one owner. There are at most d pairings. With θ=μ−c, take the two fractional block counts
   (1−θ)t/((μ−x)(y−μ)),     θt/((μ−x)(y−μ)).
The corresponding counts of x,y are exactly t/(μ−x), t/(y−μ). Both means with positive coefficient lie in [x,y]. Round both coefficients down. Owners exactly at an integral μ use singletons. The remaining demands are nonnegative integers fewer than 2d times the largest block size plus one, hence O(d²). Blocks with the same mean concatenate. Write D₀,D₁ for the two total lengths of the retained blocks. The bounded remainder and the reserved leaf will be real vertices of the central forest.

## 3. A small fixed part and two terminal offsets

Let H be the two-component forest consisting of the old tree without uv, the remainder leaves just described, the reserved leaf, and two new vertices forming the path u–z–x. These are the first two edges of the replacement path. Put λ_x=c−1. Also reserve a further isolated vertex w with λ_w=c+1. Choose λ_z so both new differences are distinct from all previous differences and at least three. This can be done by taking a sufficiently large value of size O(d): u and x have distinct offsets, and all earlier offsets have size O(d). Assign unused offsets to the remainder leaves so each of their differences is new and at least three. Save the reserved leaf for last and give it the option of two consecutive offsets, both valid. By avoiding used positions and forbidden differences to a single parent, including the forbidden differences 0,1,2, this uses offsets of size O(d²). For the two consecutive options, exclude a proposed starting point if either it or its successor is forbidden. The position of w is protected throughout.

Write k=|H|, so k=O(d²), with k−2 edges in H. Let M≥1 be a common bound on the absolute values of these offsets, including w and both options, with M=O(d²). Use the same parameters for both options:
   ρ=10(k+M+1),    t=20(k+1)(ρ+M+1),    Z=2M+3.
For each member of H and for w its rank will be r_i=ρ+λ_i. Write f_e for the absolute difference of the offsets of each edge e of H. The f_e are distinct in [3,2M].

## 4. The central forest

Take ε=0 or 1 equal to the parity of the desired g. Set
   a=k+1+t,   b=t+ε,   n=a+b,   Δ=a−b=k+1−ε.
The central ranks are A_i, 0≤i<a and B_j, 0≤j<b. For now their labels are b+i and b−1−j respectively, so a crossing edge has length 1+i+j. Every vertex of H and w is in A at the rank just prescribed. They occupy no rank ≤Z.

Use every other central vertex in one long bare tail from v to a new end y; the number of edges in the tail is 2t+ε. Its endpoint y is in A for ε=0 and B for ε=1. Set
   θ=(k+1+ε+Δ²)/2,
   r_y=t+θ−2Σ_{i∈H}r_i−2r_w+r_v+Σ_{e∈H}(f_e−1).            (1)
This is an integer. In particular θ is integral because Δ and k+1+ε have the same parity. The correction to t is strictly negative, of magnitude less than t/2. Indeed θ≤(k+2)², each r_i and r_w lies between ρ−M and ρ+M, and the edge sum is at most 2(k−2)M. Thus the correction is at most
   (k+2)²−(2k+2)(ρ−M)+(ρ+M)+2(k−2)M <0,
and is at least −(2k+2)(ρ+M)>−t/2. Hence r_y exceeds ρ+M and Z, and is an available rank in its color.

The tail must realize precisely the lengths in [3,n−1] except the f_e. The crossing incidences available are two at each unused A or B vertex other than y, one at y and one at v. There are exactly 2t+ε of each color. Their rank weight is
   a(a−1)+b(b−1)−2Σ_{i∈H}r_i−2r_w+r_v−r_y.
Equation (1) equates this with the sum of scores 2,…,n−2 except f_e−1. For example,
   a(a−1)+b(b−1)−Σ_{s=2}^{n−2}s = (n+Δ²)/2 = t+θ.

To realize these incidences, take the initial zigzag
   A_0,B_0,A_1,B_1,…,B_{Z−1},A_Z .
Its scores are 0,…,2Z−1. Keep every edge except those of scores 0,1 or f_e−1. It leaves disjoint paths and isolates, with all allowed scores below 2Z paid. Pair their tips along the paths, pair unused doubles to themselves, and pair v and y fictitiously. Reflect both rank lists about their respective maxima. The remaining scores 2Z,…,n−2 now require the initial interval 0,…,n−2−2Z. The rank-weight condition follows by subtracting the paid scores and reflecting. A first join is available between A_Z and B_Z, because A_Z has a free tip and B_Z is untouched. Thus §1 gives exactly the required path. The resulting central forest has three components: the component of u ending at x, the isolated w, and the component of v ending at y. Its ordinary differences are exactly 3,…,n−1.

## 5. Two external paths

Let x₀,w₀,y₀ denote the current central labels of x,w,y. In particular with C=b+ρ+c,
   x₀=C−1,    w₀=C+1,    y₀=b+r_y (ε=0) or b−1−r_y (ε=1).
Define
   m=2C(n−1)+w₀+y₀,    B=m−1−C,    J=m+n−1=B+n+C .
Here B is positive. Raise all central labels by B. Write X=B+x₀, W=B+w₀, Y=B+y₀.

The first external path is
   X, J, J+2, J+1, W.
Its four differences are n+1,2,1,n, respectively. It joins the first two central components.

For the next path use as low vertices W,Y together with all labels in [0,B) and [B+n,J), the latter two intervals totaling m−1 vertices. Use as high vertices the m labels J+3,…,J+m+2. We need a single alternating path from W to Y. Rank a low vertex by its label and a high vertex by J+m+2 minus its label. The required sums are 0,…,2m−1, giving lengths n+2,…,n+2m+1. Each color has 2m incidences. The high-side weight is m(m−1), and the low-side weight is
   (m−1)(m−2)+2Cn+2B+w₀+y₀ = m²
by definition of m. We have the exact total (2m)(2m−1)/2 and same-color endpoints, so §1 supplies this path.

The two paths connect the three central components into a tree. Every integer label from 0 to J+m+2=n+2m+1 occurs exactly once, and all positive lengths up to that value occur exactly once. The old edge uv has become a path of length
   g₀ = 2 + 4 + 2m + 2t + ε.                                   (2)

## 6. Inserting both unbounded collections

The edges crossing the label cut at J, meaning one endpoint below and the other at or above J, are exactly those with length ≥n. The analogous statement for the cut at J+3 uses length ≥n+2. These facts follow from the two external paths: the two internal edges in the three-vertex group at J,…,J+2 have lengths 1 and 2, and all the central forest edges have lengths ≤n−1. All direct owners are below both cuts.

Raise labels originally in [J,J+3) by D₀ and those originally at least J+3 by D₀+D₁. Then the two missing label intervals start at J and J+D₀+3 and have widths D₀,D₁. The two missing length intervals start at n and n+D₀+2 with those same widths. The old label of an owner with offset λ is B+b+ρ+λ. Thus giving new leaf i in each interval its requested label, with i starting at zero in each, produces the lengths
   n + i + c−λ,          n+D₀+2 + i + c+1−λ,
respectively. Exactly these relative permutations were supplied in §2. This incorporates all leaf counts and preserves the old labels below J. The direct demands assigned to the central part are already present on the correct vertices.

## 7. Residues and bounds

Equation (2) has the correct parity. The two choices for the reserved leaf's consecutive offset in §3 change r_y in (1) by an odd integer: its own rank term has coefficient −2 and its one incident absolute difference changes by one. All k,M,ρ,t,C and w₀ are unchanged. Consequently y₀ and then m change parity, making (2) take both possible residues of that parity modulo four. Choose the required option.

We have k,M,ρ=O(d²), t,n,C=O(d⁴), and m,B,J,g₀=O(d⁸). These bounds do not involve the unbounded demands. Every old vertex and both ends of the genuine edge uz on the new path have labels below J. For any desired g with the chosen residue and g≥g₀+4J, replace uz by a path with 4r additional vertices, r=(g−g₀)/4. This is 02_surgery, case 1: if both old labels are p,q≤r, one may reflect the entire old interval, add 2r+1 new labels at the far end opposite p,q and 2r−1 on their side, and put a link of length |p−q| at the two opposite fresh ranks r+p,r+q measured inward from that far end. The old endpoints have ranks 2r−1+p and 2r−1+q measured from the other new extreme. The remaining crossing sums are exactly 0,…,4r−1 by §1: the two colors each have 4r incidences, their weight is (4r)(4r−1)/2, and the same-color pairs rule out the no-move exception. This restores the full target length without altering any prescribed branch.

Taking an absolute upper bound for (g₀+4J)/d⁸ proves the theorem. The parameters above are constructive; no estimate of a smallest threshold is claimed.

A crude explicit choice is C₀=10²². For d≥2 the greedy old offsets in §2 are below 48d. The total remainder is ≤96d² before restoring the reserved leaf, so k≤100d². In §3 taking the least admissible nonnegative values for z and the leaves keeps M≤21,000d²: at most k+1 occupied values, at most two forbidden positions per realized difference plus five for a single parent, and at worst twice those exclusions for consecutive choices or for the two parents of z, plus the single forbidden midpoint in the latter case. The stated parameters imply ρ≤220,000d², t≤500,000,000d⁴, n≤1.1·10⁹d⁴. Since C≤n and w₀,y₀<n, we have m<2n² and g₀+4J<13n², which suffices.

## 8. Multiple simultaneous replacements

This corollary adds a dependency on 02_many and its braid/activation lemmas. For every fixed tree T and any nonempty set of designated edges, there is a finite bound on the **sum** of their new path lengths above which the result is graceful, even after attaching arbitrary prescribed numbers of additional leaves at the original vertices of T. This statement does not allow additional leaves to be inserted along the interiors of the stretches. There is no assumption on ratios of the new path lengths or on an initial labeling of T.

Otherwise take counterexamples with total lengths tending to infinity. By passing to a subsequence, each prescribed length is either constant or tends to infinity; fix the residues of the latter modulo four. Incorporate all constant subdivisions into the old tree. Pick one diverging edge uv, and temporarily give all other diverging edges lengths in {5,6,7,8} of their respective residues. The order before leaf additions and replacing uv is now bounded. Apply §§1–6 and the residue choice of §7 to uv, **without** the final +4r operation. In the exceptional two-vertex, zero-demand case the target is already a path. In all other cases the seed length g₀ is bounded. All original seed sites used as endpoints for the edges to be lengthened have ordinary labels below J, which is bounded independently of the leaf demands. For uv take uz, and on each of the other compressed stretches take a wholly internal edge with endpoints not removed during §1. There is always such an edge because the compressed lengths are at least five and the optional deletion is only of a leaf. All required additional vertex counts are multiples of four tending to infinity. Apply 02_many to all these edges at once. This contradicts the choice of counterexamples.

In particular, for fixed d there is a threshold G(d) uniform over all trees of order ≤d and all choices of designated edges, by finiteness. For lobsters with a bounded number of marked spine sites and bounded total number of genuine heads, there are only finitely many such compressed cores. The counts of their direct leaves and of the children of every genuine head can be arbitrary.

## 9. Attribution and replay scope

Related prior results of A. Younso: *Graceful trees from prescribed path extensions* (Hexagon 2612.01478v1), including fixed-core eventual long-edge cases; *Polynomial thresholds for graceful leaf extensions of arbitrary trees* (Hexagon 2611.01141v1), with prescribed leaf counts under a large total-edge condition; *A quadratic threshold for graceful leaf extensions* (Hexagon 2612.01813v1), which states sufficient conditions of 2³⁵n² final edges for an n-vertex core or two vertices with at least 16,000n new leaves each. Taking the fully subdivided tree as the core makes n depend on the path lengths. Here the long-path threshold instead depends only on the pre-subdivision core, regardless of all leaf counts. These are comparisons of scope, not assertions of priority.

The companion 02_cut.py checks 1,200 compact arithmetic cases (948 with both cuts nonempty) including demands up to 10³⁵, and four physical reconstructions with 1,081,966 total edges. The latter use smaller t, ρ and Z after direct verification of the needed rank inequalities, to keep the materialized examples manageable. They cover all four residues, a two-cut case, zero external demands by reclassifying a leaf, and one actual +4r insertion. The script tests graph connectivity and acyclicity, retained vertices/edges and demands, and exact ordinary edge differences. It is not a finite verification of the general theorem or of §8's independent braid argument.
