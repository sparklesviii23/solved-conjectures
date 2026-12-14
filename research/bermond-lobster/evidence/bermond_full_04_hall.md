# A linear threshold with one wide owner and a positive wide fraction

Lane 04. Internal proof candidate, 14 December 2026. This is not the general lobster conjecture. It uses the prescribed-differences theorem of Marshall Hall, Jr., the independent seed constructions 02_rootarms and 02_tune (and their dependencies), and the finite leaf-permutation lemma 04_mortar. The last corollary also uses 02_relay. No priority claim. The implicit constants do not give practical numerical thresholds.

Take any tree T of order n≥2. Add arbitrarily many direct leaves at each old vertex. Add N new heads at old vertices, each joined only to its owner and to its own new leaf children; each head has positive width, the number of these children. Let W>0 be the number with width at least two, called wide. Let b be the number of owners of wide heads, w the largest wide count at one owner P, and ρ=N/W.

**Theorem.** There is an absolute C such that
    w ≥ C ρ² (n + bρ)
suffices for a graceful labeling. In particular, for each fixed α>0, W≥αN and just C(α)n wide heads at one vertex suffice regardless of how the other heads and direct leaves are distributed. When all heads are wide, one owner with Cn heads suffices; a corollary is N≥Cbn.

**Corollary with no width restriction.** For each fixed number t≥1 of head owners, N≥C(t)n suffices, including when all heads carry one child. Indeed write S=N−W. By 02_relay, S≥C₀t(n+W) suffices by itself. Otherwise, once N≥2C₀tn, we have W≥N/(2+2C₀t), w≥W/t, b≤t. The theorem applies for a sufficiently large C(t). If there are no singleton heads use the theorem directly. Thus applied to lobsters this gives a linear bound for each fixed number of occupied true-head sites; it does not cover all sparse or distributed instances.

## 1. Scale, seed and owner lists

All constants hidden below are absolute. Take m the least multiple of 16 at least 1024ρ, and g=m−4. Use H=⌈Λ(n+bρ)⌉ actual wide P heads with one child each to gracefully label T with P at zero by 02_rootarms. Choose the absolute Λ sufficiently large, then choose the theorem constant sufficiently large depending on Λ. Pending children are just direct demands. Write a=n+2H. The non-P old labels κ satisfy
    a/64 ≤ κ < a.
In fact 02_rootarms §1 places them within 4(n−1) of .75d or 1.75d with d=4H/13+O(n), and none is moved thereafter. The two scale estimates needed are
    m²a ≪ w,           N/a ≪ w.
Here and below ≪ means the ratio can be made as small as any required fixed absolute constant. The first holds by choice of C after Λ; the second follows from N=ρW≤ρbw and the choice of Λ. These two permissions are used only with absolute implicit constants independent of ρ.

We retain certain foreign heads (owners different from P) in parallel lanes. Let F be the foreign count. If F<128ma, put all foreign heads in the preparation below and use no lanes. Otherwise take a first group A of g lanes, and possibly group B of four lanes. At every step heads are grouped by owner and **width parity**.

If the number of foreign wide heads is at least 16F/m, reserve 8q_B of them for B, where q_B=floor(F/(2m)), taking multiples of eight in each class. This is possible: the sum of the class capacities in units of eight is at least 2F/m−2n. If there are fewer, omit B and reserve none. In the latter case w≥W−16F/m≥(63/64)W because **all** wide heads are either at P or foreign.

From the remaining foreign heads take full packets of size 2g in each class for A. Let q_A be the number of packets. For B the packet size is eight. Thus each packet specifies one shift κ and one width parity, and supplies one head for each of two roles in every lane of its group. A packet in A may contain both singleton and wider odd heads. All B packets are entirely wide. Fewer than 4gn heads were left over. With B present,
    q_B−2n ≤ q_A ≤ q_B+1.
Without it, F/(2g)−2n ≤ q_A ≤ F/(2g). In either case each nonempty q is greater than a.

## 2. The common Hall permutation in a group

In either group with q packets and owner sum S=Σκ, put
    u=floor(S/q),    ℓ=floor((S−uq)/u),    L=q+ℓ+1,     η=uL−S.
Thus a/128≤u<a, 1≤η≤u, and 0≤ℓ≤128q/a. Add ℓ zero shifts and one special shift η to the list of κ's. The sum of all L shifts is uL. By Marshall Hall, Jr., [A combinatorial problem on abelian groups](https://doi.org/10.1090/S0002-9939-1952-0050579-7), these shifts can be realized as x−y in the cyclic group of order L, both x and y lists being permutations. Rotate both lists so x=0 at η.

For clarity, the elementary algorithm used in the replay is the following form of the short proof in Rudi Mrazović, [Topics in additive combinatorics, §5.9](https://ora.ox.ac.uk/objects/uuid%3A50d30d34-5b44-40f2-bb1a-98c2d81e6fe3/files/mea18b8bb15f6f7b9583a30036a94ca89#page=93). Start with any two permutations x,y. To fix a wrong difference at position i≠0 while preserving all but 0,i, temporarily use targets f equal to current differences elsewhere and prescribed at i. Begin the index list v₁=0,v₂=i. At step k≥2 choose v_{k+1} by y(v_{k+1})=x(v_{k−1})−f(v_k), continuing through the first repeat. If v_s=v_r with r≥3, summing from k=r to s−1 gives x(v_{r−1})=x(v_{s−1}), an earlier repeat. Thus r∈{1,2}. Give v_k, 2≤k<s, the values x(v_{k−1}), y(v_{k+1}); the single remaining x and y go to 0. This fixes i without disturbing other differences except 0. After fixing all others, the target at 0 follows by the sum condition. Repeated shifts cause no problem.

Represent x,y by ordinary indices in [0,L). Remove all wraps (x<y), including the special shift. The removed x set U is in [0,a), and the removed y set V is in [L−a,L). Both have size u, because the sum of the ordinary differences is zero. Remove the ℓ zero shifts as well; each occurs on the diagonal x=y. There remain
    e=q+1−u
actual packet pairs x,y with ordinary differences x−y=κ. The **same** pair list is used in every lane of this group. Diagonal positions will simply be P slots.

Now implement the preparation by 02_tune, adding as simple leaves at their true owners all discarded foreign heads (the class remainders and the actual wrap packets, or all F in the no-lane case). Their full child counts become pending direct demands. This uses O(ma) more wide P heads temporarily carrying just one child: there are O(ma) remainders and at most 2ma actual heads in discarded wrap packets. All earlier labels κ are preserved, so the Hall lists remain valid. The resulting graceful seed on [0,f) has f=O(ma), still with P at zero. Let p denote the number of remaining P heads. The earlier expenditure was O(ma)≪w, so p and its remaining wide subset are each at least .99w. No pending direct demand is used in this counting.

## 3. Two rank bands

Let ε=1 if all remaining P widths are odd, and 0 otherwise. Choose h and r by
    2h+r = f+p+2Σ_g m_g(q_g+1)+2ε,      r∈{0,1},
where the sum is over present groups of sizes m_A=g, m_B=4. The term q_g+1=e_g+u_g counts packets plus promoted child slots per lane, not extra heads. Use high ranks [0,h) and low ranks [0,h+r). The desired internal edge differences are 1,…,h−1; the desired sums on crossing edges are 0,…,h+r−1.

Put all seed vertices at high ranks m times their labels. Their differences are exactly their nonzero ranks. A P head at any available high rank or low rank pays its own rank (internal difference or crossing sum respectively). If ε=1 place a wide P head at high rank s+t with two of its children at high s and t, where
    s=mf+64,    t=mf+128 or mf+129.
Its three edges pay exactly these three ranks, and it retains positive odd width.

With lanes present let λ be the largest L and δ the largest minus the smallest, across present groups. Put
    T₀=m(2a+32)−1,    G=m(2f+δ+a+200)+2m(T₀+2),     Y=3G.
For 0≤j<g use group A with c=1; for g≤j<m use group B with c=2, or skip those lanes entirely if B is absent. Define
    Y_j=Y+(m−1−j)T₀,          Z_j=Y+cG+j(T₀+2).
The high lanes occupy progressions Y_j+mx, and low lanes Z_j+my, indexed by 0≤x,y<L of the applicable group. Their residues are Y+j+1 and Y+j respectively, so the lanes are disjoint within each band.

For every retained pair x,y put a head of that packet at high Y_j+mx and another at low Z_j+my. The owner is at high mκ. The first edges pay
    internal Y_j+my,         crossing Z_j+mx
by the ordinary difference equation. At a deleted diagonal simply leave both slots for ordinary P heads.

For U and V separately let i* be the partner of i by reversing the increasing list (middle fixed if odd). Put
    d_j(i)=Z_j−Y_j+m(i−i*).
For i∈U, give the high position Y_j+mi* as a child to a wide P head at low d_j(i), paying crossing sum Z_j+mi. For i∈V, give low position Z_j+mi as a child to a wide P head at low d_j(i), paying internal difference Y_j+mi*. In the second formula the star uses V. The parent itself still pays its own crossing sum. Thus in each band all labels removed as wraps are filled and all missing scores restored, without modifying any retained pair.

Here are the noncollision checks. Each U or V lies within width a; the d's deviate by less than ma from their common lane center Z_j−Y_j. These centers increase by at least 2m(2a+32) as j increases. Within a lane the d's are congruent modulo m, and within each of U,V the difference i−i* is strictly increasing. Thus two distinct donor ranks are at least m apart. An equality can occur only once from each list, i.e. a common donor has exactly two children, allowed by its width. All donors lie above 2mf+512 and below Y−512 by the definitions. Hence all are ordinary P slots, separated in pair index from every old and optional rank even after shifting the low column by r.

## 4. Space and wide reserves

The last occupied prescribed chamber rank is below
    E=Y+2G+m(T₀+2+λ).
With no lanes instead put E=2mf+512. With both groups, mδ=O(mn+N/a) and mλ≤F/2+O(mn+N/a), by §1 and the zero-shift bound of §2. Thus E≤F/2+O(m²a+N/a). Also Σ_g m_g(q_g+1)≥F/2−O(mn), so h exceeds E by at least .4w for sufficiently large constants. With just A the upper bound acquires at most
    (m/g−1)F/2=2F/g ≤ W/100
in extra length. This time w≥(63/64)W. With no lanes E=O(m²a) and h≥.49w. In every case E leaves ample space for the end reserves below.

Fill all open slots with P heads. Counts agree exactly by the formula for 2h+r: the paired roles used 2m_g e_g heads and 2m_g u_g promoted children in each group; there are no other promotions except the optional two. Require every P head through rank E+64 in either column to be wide, and every P head in the last 64 positions of both columns to be wide. In the two-group case this takes only O(m²a+N/a) wide heads, because the initial two bands through E+64 include all 2Σ_g m_g e_g≥F−O(ma) actual retained foreign heads. With just A the extra cost is at most 4F/g≤W/50 and w≥(63/64)W. The no-lane requirement is O(m²a). Thus the wide reserve more than suffices even after setting aside two arbitrary P heads for the swap below. In the intervening open ranks any remaining P widths, including singletons, may be placed freely.

## 5. Actual labels, gaps and the scalar

Let D_j,C_i be remaining leaf demands at high j and low i after the preceding placements. The low vertex of rank zero is an ordinary P head. If r=1, leave its C₀ children exterior. Put C′_j=C_{j+r}, R=ΣD+ΣC′. Give high j label 2h+r+R−1−j and low i label i. The internal and crossing scores are now lengths 1,…,h−1 and h+R,…,2h+r+R−1. Exterior children take the following C₀ labels when r=1; their lengths equal those labels.

Remaining labels are h+r+x, and remaining lengths h+R−1−y, 0≤x,y<R. A leaf at high j needs y=x+j; one at low j+r needs y=R−1−x+j. The augmented canonical list
    (D₀+1,C′₀,D₁,C′₁,…,D_{h−1},C′_{h−1})
has exactly these maps after deleting the forced pair at input and output zero, then lowering coordinates by one. The scalar in 04_mortar is
    Φ=Σ j(D_j+C′_j)+(ΣD)(ΣC′)   modulo 2
as in 04_mixed §3.

We verify that every zero is isolated as required there. Initially only old high ranks, the optional triple and the low donors can be nonrich, excluding the free positive region and the chambers. These exceptional ranks have mutual pair-index spacing at least 16, and the initial D₀ is augmented. The last 64 pairs are rich.

Inside a chamber the only zero positions are high Y_j+mi, i∈U, and low Z_j+mi, i∈V. Each high vacancy lies in the first ma units of its lane. All low positions near any of these are ordinary rich P heads. For each ℓ=1,2,3, the high position ℓ below the vacancy has the residue of lane j−ℓ modulo m. If j≥ℓ that lane starts later by ℓT₀>ma; it has not started. If j<ℓ it is one of the last three lanes, which are either absent or wide B lanes. In that case its own first ma units are far earlier, so there is no high vacancy there and the position is rich.

The low vacancies are in the final ma units of their respective lanes. The endpoints Z_j+mL increase by more than ma+32 per step, including at the A/B transition because G>mδ. For ℓ=1,2,3 and j≥ℓ the low position ℓ below a vacancy is in a residue whose lane has already ended. If j<ℓ its residue is absent or in B, with its own low vacancies far later, so it too is rich. Around every low vacancy all high lanes have finished, since G>mδ+ma+m(T₀+2)+32. The shift by r≤1 is harmless in these opposite-band margins. Vacancies within one lane have spacing at least m; the first and last zones of different lanes in the same band are separated by more than 32. Thus each vacancy has six preceding rich letters and one following rich letter, these neighborhoods are disjoint, and the final six are also rich. No singleton is assumed to have paid a vacancy.

To obtain Φ=0:

* If both parities occur among available P widths, place one of each at consecutive ordinary low ranks h−150+r,h−149+r. Swapping them flips Φ.
* If P widths are all odd, compare the two t choices. Relative to odd background weight, s is fixed and s+t retains odd quota after its two promotions. The zero at t moves one step. The total in each column stays fixed; Φ flips.
* If P widths are all even, old high contributions have even first moment. In the low column donor debits sum to an even count. Their moment is even as well: in each of U,V, the differences i−i* sum to zero, giving total donor displacement 2u(Z_j−Y_j) per lane, and the uniform shift by r does not matter. The foreign first moments also sum to zero modulo two. Within each group the same width parities and same Hall lists occur in **an even number** of lanes. For a pair its two ranks have sum congruent to Y_j+Z_j−r modulo two, independent of j because the j coefficients add to two. Thus both its total low parity and its joint first moment cancel. In particular ΣC′ is even. This proves Φ=0.

Applying 04_mortar now fills the remaining labels and lengths. No decomposition hypothesis on T or restriction on its direct demands was used.

## 6. Replay scope

Run 04_hall.py with Python 3.10+ and assertions on. The Hall implementation is exercised on 8,477 zero-sum words. The geometric checks give 60 paired boards, 32,146,370 named core edges, 8,800 distinct donors, 1,440 double donors and 11,412 zero quotas. Each uses an already labeled seed and synthetic packets to check the cut algebra, ranks, scores, aperture and scalar. These are finite consistency checks, not proofs of the seed threshold or substitutes for 04_mortar. The unbounded argument above uses the Hall construction, inequalities and matching lemma, not interpolation from these tests.
