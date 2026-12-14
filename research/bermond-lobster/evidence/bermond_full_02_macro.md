# A mixed-owner arm extension with no direct-leaf bound

Research proof candidate, 14 December 2026. Not a proof of Bermond's conjecture. Absolute constants below may be large; no priority claim. See §§7–8 for limits and dependencies.

**Theorem.** Let a tree have a fixed graceful labeling on the integers [0,a), a≥2. Give each of its old vertices any number of new direct leaves. Also add H new two-edge paths, each starting at **any** old vertex, with all other vertices new and distinct. Suppose H≥C a for a sufficiently large absolute constant C, and at least H/5 of these arms start at label zero. Then there is a graceful labeling preserving **every** old label.

In particular the number of arm owners need not be bounded, there need not be any direct demand, and the nonzero owners have no multiplicity, parity or adjacency requirements. Nor must the zero owner be the largest owner. All integer intervals below are half open. A head is the first added vertex in an arm, its tip is the second. The method is to reserve a central leaf interval using 02_mass §§2–3, then put the arms in four rows subject to three simultaneous partitions. This use of a reserved interval for arbitrary demands does not assume any unproved extension of a tree labeling.

## 1. Preparation

Defer all direct leaves at zero; they can be appended last on consecutive new largest labels. Write the other direct demands as even parts with total 2n and at most a remainders. Fix

    m=10^13 a+2,  k=10000a+1,  q=m+2k.

If n<20m set m=q=0, R=0, Q empty and put all these demands in preparation. Otherwise use 02_mass §§2–3 with these m,k and R=2n+m. Those sections require no later congruence on the number of arms; they prove the following exact statement. Apart from O(a) direct demands put in preparation (the remainders and 2k deferred demands), the direct demands and q additional reflected requests use each input z in [0,R) once and each output in [0,R) once by

    z ↦ z+m−j             for a direct leaf at owner j,
    z ↦ R−1−z+r           for one reflected request at each r∈Q,

where Q is a set of q distinct integers, |r|≤3m, and ΣQ=−q/2. Indeed k is in the stated range there, m/2+k even, and the tuning of §3 uses no arm counts. This interface is also true in the empty case.

By 02_tune, assign the O(a) preparation demands at cost O(a) zero-owner arms, keeping all old labels. The resulting order is A₀=O(a); call the remaining number of arms h₀=H−O(a). Spend another v zero-owner arms by 02_arms, making the new order A=A₀+2v, and define

    d=2A−1,         h=h₀−v=4d+g.

Choose v so h is even and 40a≤g<40a+34. Indeed g decreases by 17 at each increment of v; the needed parity leaves step 34. Since H/a is sufficiently large, v=H/17+O(a)≥2A₀−1 as required by 02_arms. Also

    d=4H/17+O(a),     remaining zero-owner quota ≥ H/5−H/17−O(a) ≥ .59d.

Here and throughout we take H/a sufficiently large. In particular O(a), including any fixed multiple of m, is arbitrarily small compared to d. All owner labels of the remaining arms still lie in [0,a).

## 2. Geometry and first edges

Use [A,A+2h−q) both for new labels and for new differences. The q reserved head tips are not yet present. Put

    ℓ=(h−q+m)/2,   t=(h−q−m)/2,  B=A+ℓ,  J=A+t,  V=B+J−1=d+h−q.
    s=t−d.

Then ℓ−t=m. Every head will be above the cut B (meaning ≥B) with first difference ≥J. Exactly ℓ tips are below B, the others t above it. Every tip below B must pay a difference ≥J, and every tip above B must pay a difference <J.

List the h owners in nonincreasing order, repeated as prescribed. Write u for the first owner. Give the first portion of the list to a consecutive band of heads starting at L₄=B+d. In this band, and independently in the later band, the first differences x−owner(x) strictly increase with head labels x. In a length N band starting at L whose first owner is w, they fill [L−w,L+N) except w holes. The holes occur at a drop from owner p to owner p′ after i positions, including a terminal drop to zero: they are

    [L+i−p,L+i−p′).

Let e be the number of the first band's holes strictly below 4.5d. This does not depend on the band's precise length as long as that length is at least 1.2d: any hole that early is determined by the first 1.1d entries since L₄=3.5d+O(a). Use band lengths

    N₄=2d+1+m−u+q+e,    N₇=h−N₄=2s+u−e−1,

both 2d+O(a). The second band starts at L₇=L₄+N₄+s. Let w be its first owner. Let E₄,E₇ be the two sets of holes, of sizes u,w. In particular the later holes stop short of the right endpoint by at least .59d: all final zero owners are in that band or the entire band is zero. Put

    b=d+m−u,        c=s−w.

The physical label intervals, in order starting at A, are as follows:

| roles | widths |
|---|---|
| T₁,T₂ (low tips, split below) | total ℓ |
| T₃ | d |
| H₄ | d+1 |
| H₅ | b+q+e |
| T₆ | s |
| H₇ | c+u−e |
| H₈ | s+w−1 |

Here H denotes heads, T tips. Thus H₄,H₅ make the first band and H₇,H₈ the second. Reserve q heads in H₅ at the exact labels V+r for r∈Q; all lie inside since V=5d+O(a). Their first owners are still determined by the list. Their tips will come from the reserved interval.

After first differences, the available second differences are

* Z₁,Z₂ partitioning [A,J) with widths d,s;
* Z₃=[J,L₄−u), width b;
* Z₆=[L₄+N₄,L₇−w), width c;
* E₄ and E₇.

All named intervals with subscript i are within O(a) endpoint errors of [(i−.5)d,(i+.5)d). They are separate roles for labels and differences even if numerical coordinates coincide.

## 3. Paying all holes and one sign correction

Split T₁,T₂ into widths s+e and d+m−e. For a required difference z use x−y=z with (head,tip) x,y in these rows:

| z | x | y |
|---|---|---|
| E₄ below 4.5d | H₅ | T₁ |
| E₄ at or above 4.5d | H₇ | T₂ |
| E₇ | H₈ | T₁ |

Indeed the first set lies within O(a) of [3.5d,4.5d], the second within O(a) of [4.5d,5.5d], the third in [6.5d−O(a),7.91d+O(a)]. The respective possible differences cover [3d,5d], [4d,6d], [6d,8d] up to O(a) endpoint errors. Thus each choice permits at least .07d possible pairs; greedy disjoint choices avoid earlier assignments and reserved heads. In the third row one can use H₈ even though the first edges there may have zero owners.

There will be exactly one exceptional negative arm, with x∈H₄,y∈T₆,z∈Z₂ and x−y=−z. Choose z between 1.99d and 2.01d in the residue class specified below, then take any available pair; there are Ω(d) choices.

All remaining second edges must take the form x−y=z. Their populations now agree in each of the four rows:

    row    head   tip   difference    size
     A      H₄    T₃       Z₁           d
     B      H₅    T₂       Z₃           b
     C      H₇    T₁       Z₆           c
     D      H₈    T₆       Z₂           s−1.

We will perturb these sets at their mutual boundaries while keeping these row counts. At the initial interval assignment of §2 let S be the sum of all new labels, U the sum of all heads, P the sum of all remaining h owners, and W=qV−q/2 the sum of the q reserved heads. The sum, over the four rows, of their defects Σx−Σy−Σz is exactly

    M=3U−2S−P−W+2z₋,

where z₋ denotes the negative arm's difference. Indeed the labels of all tips sum to S−U and the required second differences sum to S−U+P. Reserved heads are excluded from second edges; all positive exceptional rows have zero defect, the negative one −2z₋. Choose z₋ modulo 3 so M is divisible by 3.

Now M is positive and O(ad). For a check, a length l interval starting at k sums to l(2k+l−1)/2. Summing the two bands with the displayed lengths gives

    3U−2S−W= d(g/2−3e+3u−3)+O(a²).

Here the error has an absolute constant since m,q,g,u are O(a); explicitly it is
    (g²−3g(m+q+e−u+1)+3(m+q)²+3(m+q)(e−u+1)+q)/2.
With u≥e, P≤a(4d+g), g≥40a and z₋>0, this proves the stated estimate.

## 4. Exact correction by adjacent exchanges

For clarity the elementary exchange fact used here is the following. At a boundary between two sets filling the intervals immediately below and above it, an exchange trades one left position with one right position. The left sum increases by their distance and the right sum decreases by the same quantity. One may achieve **any** desired integer gain of order ad between c₁ad and c₂ad, for positive absolute constants c₁,c₂, using O(a) disjoint exchanges confined to a fixed small window of width, say, .001d on either side; O(a) arbitrarily forbidden positions are harmless. Indeed split the amount into O(a) integers in [⌈.0004d⌉,⌊.0008d⌋]. For large d the sums for consecutive sufficiently large numbers of pieces overlap, and a target smaller than this range can instead use a smaller fixed pair of scales chosen below c₁. Each piece admits Ω(d) choices of a pair, so choose greedily.

First exchange heads of H₄ just above L₄ with tips of T₃ just below it, lowering U by exactly M/3. The gain is Θ(ad), as required. Move the first owner with its head, never changing any prescribed multiplicity. For each such swap between head x and tip y, with owner j, the formerly used first difference x−j is now free and y−j must be used. Choose y at distance at least a from L₄. Then y−j belongs to Z₃, while x−j is an occupied first difference. Require all new y−j to be distinct and avoid previous prescribed cells; this removes O(a) more possible choices for any specified exchange distance (the function x↦x−distance−owner(x) is strictly increasing on the original band). Thus change Z₃ by replacing y−j with x−j in the same row. Its new members remain within .001d+O(a) of the boundary. No exceptional or reserved head or tip is touched. In particular the rank cut condition still holds. This reduces M to zero.

Each row now has defect O(ad): before perturbation each consists of intervals of equal width up to O(a) changes, the nominal centers satisfy x=y+z, and only O(a) assigned roles have been removed or changed, each with value O(d). The remaining defect vector has sum zero. Use four more boundary exchanges. In the following list the arrow shows transfer of a positive amount of defect, i.e. the first row's defect decreases:

| exchanging | transfer |
|---|---|
| H₄ and H₅ | B→A |
| Z₁ and Z₂ | A→D |
| H₇ and H₈ | D→C |
| T₁ and T₂ | C→B |

This is a directed cycle. Therefore the linear equations setting all four defects to zero have integral transfer amounts of size O(ad); add a common integer to all four so each lies between ad and a fixed multiple of ad. Apply the exchange fact independently at the four boundaries, excluding all reserved positions and exceptional assignments. The head exchanges here need only switch **second-edge roles** of already labeled heads, not their ordered owners or first edges. No rank moves across the required cut.

## 5. Completing the arms and the direct demands

In each remaining row of type i,j,k we have i=j+k, equal counts and zero defect. Translate its three sets to x−id, jd−y, kd−z. Each differs in only O(a) members from [−(d−1)/2,(d+1)/2), and each is contained in its 1.01 enlargement by the displayed window sizes. Their total weight is zero. Apply the robust centered additive transversal of 02_centered independently to the four rows. This provides x=y+z exactly. All used labels are distinct, all first and second differences are distinct, and both cover precisely the intended intervals.

Every present edge crosses at B exactly when its length is ≥J. This holds for earlier edges (both endpoints and lengths <A), all first edges, and the rows and exceptions above: a low tip gives a high length and a high tip a low length. The sole negative edge has two high endpoints. Shift all present labels ≥B upward by R. Exactly the labels B+[0,R) and the differences J+[0,R) are missing.

Use the assignment of §1. A direct input z gives a new leaf at B+z attached at j, with length J+z+m−j. A reflected input z gives the tip at B+z of the reserved head V+r+R, with length J+R−1−z+r since V=B+J−1; this quantity is positive by the assignment. Thus all prescribed leaves and arms are present and both intervals are filled. Append the deferred zero-owner leaves. This proves the theorem.

## 6. Additional implications

One can also have an arbitrary collection of P extra heads of widths other than one, at any old owners, provided H≥C′(a+P) and the zero-owner proportion is at least 1/5+δ for fixed δ>0, with C′ depending on δ. First attach these heads as ordinary leaves using 02_tune at cost O(a+P) zero-owner arms. Carry their child counts as direct demands. The remaining quota fraction still exceeds 1/5 for sufficiently large C′. The same reasoning allows any fixed proportion **strictly above 3/17** instead of 1/5 in the main theorem: if the proportion is 3/17+δ, the remaining zero-owner quota exceeds (.5+δ)d, so the upper end of E₇ stays a fixed positive fraction below 8d. The exception choices in §3 need only Ωδ(d) options.

More generally if a given tree can be made graceful with a specified zero by retaining some real heads there as leaves, and the remaining budgets satisfy the hypotheses, their child counts too may be added later. An explicit rooted seed example is 02_oneall §1: a caterpillar with a chosen internal spine vertex at zero uses at most the square of its order in total seed positions, the fillers being **real** heads or direct leaves at that site. This observation does not itself produce a rooted seed of bounded size for every unlabelled tree.

## 7. Limits

Large zero-owner supply is used to pay for preparation and to keep the last first-difference holes clear of the very largest differences. The proof is not an obstruction when this method runs out of arms. Likewise no density of one-child heads in an arbitrary lobster is asserted. The result covers every distribution across up to five sites when the largest prescribed site can be put at zero and there are sufficiently many arms relative to the retained core. It is not a universal solution for forests or for all lobster heads.

## 8. Dependencies and replay

The ingredients are 02_arms via 06_interpolation, 02_centered, 02_tune, and only 02_mass §§2–3. The robust transversal is asymptotic. In the script its presence is tested by verifying its input conditions, not by presuming a finite matching cutoff or replacing the theorem by numerical search. See the script for additional small physical fixtures.

**Replay scope.** Save 02_macro.py and run with Python 3.10+ and assertions. Its 36 large four-row and seven large three-row tests compress the ranks, check exact row and interval partitions, recalculate the moment formulas, carry out 4,979,559 exchanges, and verify the centered hypotheses on 165 residual rows. The direct/reserved fixtures use a small exact artificial supply with q=6 or 14 where one direct leaf uses x=q/2→q, reflected inputs fill the rest in order, giving ΣQ=−q/2; they test the **interface**, not the enormous constants of 02_mass. For small ordinary fixtures the script directly matches second edges respecting the cut, not necessarily the same individual positive rows. It verifies 17 four-row shaped examples including eight direct gaps and twelve with three arm owners, and seven arbitrary-root shaped examples, 1,629 actual edge differences in total. Small fixtures do not instantiate the asymptotic matching assertion.

