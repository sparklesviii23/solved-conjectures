# Mixed α block with a five-head interior

Private cloud research. Sufficient rule only, not the full lobster theorem. This uses the rank-mask idea of 05 combined with a cross-color cut. No priority claim.

## 1. Scope

Write E for one bare spine vertex and H_a for one spine vertex with a head bearing exactly a leaf children. All occurrences are independent. For any a,b,c,d≥1 and z≥0 the following has an α labeling with input rank and output corank both 1:

    E H_a E H_b H_z H_c E H_d E.

Thus z=0 means a direct leaf on the middle vertex, not an empty vertex. With z≥1 the middle H run has length three. By the two-site pump of 04_runs the first and last occupied runs may independently be **any odd positive length**, with every head width positive. The pump certificate is repeated in §4. Equal-port α blocks may be appended arbitrarily via the usual row rule. In particular this result does not impose a bound on the number of occupied sites.

## 2. Eight templates

Use independent ranks 0,…,size−1 on each of the two bipartition classes. Every edge rank sum must occur exactly once from 0 through the order minus two. The four H sites carrying a,b,c,d are in A; the spine starts and ends in B. Initially z=0. The seven-digit column in this table gives B ranks h₁,h₂,h₃,h₄,u,v,w of the four heads, then the **interior** B spine sites in order. The B spine order is 1,u,v,w,7. The extra head at v belongs to A.

The word lists A in rank order, digits 1,2,3,4 for the four A spine sites, digit 5 for the head at v. Letters a,b,c,d are leaves at h₁,h₂,h₃,h₄ respectively. The notation j:t means insert arbitrarily many copies of t just before base A rank j; j is zero-based, including the end. Independent insertions at one position can be made in either order.

    row  B        A             y   insertions
    1    0243568  1daa2bb354    7   4:dda 0:a 4:b 7:c
    2    0528364  1baca3c2d54   7   7:bcb 0:a 5:c 11:d
    3    0258436  1bad2a534     5   8:dcc 0:a 3:b 9:d
    4    2065438  2bbc1ac354    7   6:dda 5:ccb 0:b 3:a
    5    0685243  125ba4dccc3   3   7:b 11:c
    6    0358264  1c2ab3d54     7   5:cb 0:a 9:d
    7    0523468  1ca2cabb354   7   8:cbb 7:db 0:a 3:c
    8    0256438  1ba2d53cc4    5   none

Here is a finite verification in elementary set arithmetic; the script's check function gives executable details. For each A symbol take its set T of adjacent B ranks, i.e., for sites the head and two B neighbors, for 5 only v and for a leaf only its head. The seven digits together with 1,7 are 0,…,8 and each site and 5 occurs once. Start with M empty. On each symbol verify T disjoint from M and 0 in their union; form the next M by deleting 0 from the union and subtracting 1 from each remaining member. Each base ends at M={0,…,7}. Each of the 25 insertions, read from the stored M at its listed position, returns to the identical M. These checks prove the α property for all repetitions: before A rank i the mask M consists precisely of offsets of previously supplied sums at least i, and every lower sum has occurred once.

Let k be the current A rank of 5. The last unchanged B cut y has the following property for every edge (i,t), i in A:

    t<y  iff  i+t<k+y.

Verify this first on the displayed base word. Every insertion before 5, together with the whole prefix before its position, uses only B ranks below y. Every insertion after 5, together with the whole suffix after its position, uses only B ranks at least y. These tests are also in check. The relation follows under repetition: for a pre-5 insertion only earlier edge coordinates fail to shift with k, and those coordinates remain strictly below the moving threshold. For a post-5 insertion only later edges shift, and they stay above it. New edges are on the required side since their A positions are strictly before or strictly after k and their B ranks are on that same side.

Increase each B rank at least y by z, and give the z children of 5 the new B ranks y,…,y+z−1. This increases exactly the old sums from k+y onward by z and supplies the z missing sums. Since 1<y≤7, both ports are unchanged.

## 3. Coverage without arbitrary finite searches

The sets below give the width conditions used at each row, for positive a,b,c,d. Predicates are sufficient, and follow by subtracting the base counts and repeating the indicated letters.

    1  d odd, a≥2+(d−1)/2, b≥2.
    2  b odd, c≥2+(b−1)/2, a≥2.
    3  c even, d≥1+c/2, a≥2.
    4  c,d even, a≥1+d/2, b≥1+c/2.
    5  a=d=1, c≥3.
    6  b=c.
    7  b−d even and at least 2, c≥2+(b−2−d)/2, a≥2.
    8  (a,b,c,d)=(1,1,2,1).

In row 7, first add d copies of db; then (b−2−d)/2 copies of cbb; the remaining increases are single letters. The other rows read directly.

Reversing the order and complementing both classes interchanges input and output. Thus assume b≤c, and if equality use row 6. Suppose b<c.
* If a=d=1, row 5 or row 8 applies.
* If a=1,d≥2, use reverse row 1, since c≥2. If d=1,a≥2 use row 1 when b≥2 and otherwise row 2.
* Let a,d≥2. For b odd, row 2 applies since c≥b+1. For b even, use reverse row 3 if a≥1+b/2. It remains that 2a≤b.
* If d≥a, use reverse row 1 for odd a (then a≥3), reverse row 4 for even a (using that b is even).
* If d<a, use row 1 for odd d, row 7 for even d. In the latter case d≤b−2 and c≥b+1 is more than sufficient.

This settles all parameters, independently of the optional cone replay.

## 4. End pump and append

Given a nontrivial α row beginning in a bare B vertex of rank 1, insert two H sites of widths s≥1,t≥0 directly after it. Keep the bare rank 1, move all other B ranks up t+2, and all A ranks up s+2. The first added site is A rank s−1, its head B0, children A0…s+1 except s−1,s. The next is B rank t+3, its head A rank s, children B2…t+1. The original B0 takes t+2, and the second added site takes the rank displaced from the original leading bare vertex. The first four groups of new sums are 0…s+1 except s at the first head, s on the initial edge, s+2…s+t+1 and s+t+3 at the second head, and s+t+2 on the new intersite edge. The old connection from the bare vertex to its neighbor is now from the second inserted site. It and all other old sums increase by s+t+4. This proves both ports persist. Reversal gives the output operation. When extending the two outer runs retain their innermost H in §2 and insert the other pairs from the inside outward.

If α rows have matching last corank and next first rank, align colors so the new edge joins unlike colors. Increase both new color-rank sets by the respective old color sizes. This makes the bridge sum one greater than the previous maximum and moves all new internal sums up by the previous order. Any resulting α row is graceful by giving A rank x ordinary label x and B rank y the label order−1−y. This argument gives the claimed compositional use.

## 5. Replay

Run python3 bermond_full_02_mix.py without -O. The finite template and insertion checks prove the first part of §2. As an independent arithmetic cross-check of §3, classify a,b,c,d as 1,2, odd ≥3 or even ≥4. Sort the entries ≥3 by increasing value with ties by increasing index. For every such order, choose the minimum base of those parities satisfying that ordered list and independently increase any suffix by any even integer. This covers all choices, by successively adding the nonnegative even differences of the gaps from their minima. For each cone the script verifies that a row or its reversal attains the base and all increment generators by nonnegative combinations of listed insertions. It expands examples as a regression only. Transcript: rows 8 periods 25 classes 1040 trees 3120 edges 1231872.
