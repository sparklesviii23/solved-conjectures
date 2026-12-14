# Singleton arms distributed on arbitrary trees: a linear sufficient count

Lane 02, 14 December 2026. Research proof candidate. No initial graceful labeling and no constraint on the distribution of the arms. This supersedes 02_relay for this particular statement. It is not a proof of Bermond's conjecture or of the graceful tree conjecture for all orders. No priority claim is made.

**Theorem.** Start with an arbitrary tree T of order n≥2. Add H two-edge arms in any distribution at its vertices; each consists of a new head and a new leaf child. Also add arbitrary direct leaves at original vertices and P further heads with arbitrary positive numbers of leaf children. These are all new vertices. There is an absolute constant C such that
    H ≥ C(n+P)
suffices for an ordinary graceful labeling. In fact a most frequent arm owner X can be put at zero. Every old vertex and the P additional heads can be placed within O(n+P) of zero, independently of H, the numbers of direct leaves, and the P widths.

We use the direct-demand interface 02_mass §§2–3 (as summarized in 02_macro §1), the interval trades in 02_macro §4 and the asymptotic robust transversal 02_centered. The new point is an intentionally incomplete initial labeling, with both missing labels and missing differences available in controlled positions. Only actual arms are used. All intervals are half-open.

## 1. An ordered injection on the old tree

Count the P additional heads temporarily as leaves of T, their eventual children as direct demands. Write N=n+P, a=1024N. Sort all b≥1 positive arm owners by decreasing multiplicity, breaking ties arbitrarily, and let X be the first. We can assign the N vertices distinct nonnegative labels that are multiples of 16 below a, with all edge lengths distinct, X=0, and owner i (one-based) at label at most 256i.

Here are details. Put X at zero. After each owner, ensure that the owners so far and every branch vertex of the minimal subtree spanning them are assigned. When adding a vertex outside that subtree, its path joins at one point. If this point is a newly required branch vertex, process it immediately before the new owner; as a previously unmarked vertex of the old subtree it had degree at most two there. The new owner has at most one neighbor among the previously marked vertices in this case. An unmarked owner already on the subtree has at most two such neighbors. Skip anyone already assigned. Continue with the other vertices in any order by the same rule, ensuring full coverage. Each step has at most two already labeled neighbors. A candidate label must avoid previous labels, coincidences of either new length with any old length, and at most one midpoint. When j vertices are labeled these exclude at most j+4(j−1)+1≤5j possibilities. Choose among the first 5j+1 nonnegative multiples of 16. At most 2i−1 vertices have been assigned by owner i; all vertices have label below a. This proves the assertion.

Defer all direct leaves at X until the end. Use the direct-demand interface of 02_macro §1 on the remaining direct demands indexed by these actual labels j<a. There is no need for any initial graceful labeling to form the interface: only the ranks and demands enter. It puts O(a) direct leaves in preparation and leaves the following data for later:
    m,q even of order O(a),    Q a set of q integers,    |r|≤3m for r∈Q,
    ΣQ=−q/2,   R an interval length.
There is a permutation on [0,R) given by z↦z+m−j for each residual direct leaf at j, and z↦R−1−z+r once for each r∈Q. This includes the empty case m=q=R=0. Here and below O(a) permits the fixed absolute constants in that lemma. Label the preparation leaves now, still greedily on multiples of 16, maintaining all distinct labels and edge lengths. The total number N₀ of occupied vertices is O(a), their labels and lengths also O(a). The original arm-owner labels have not moved.

## 2. A large almost-filled base

To make all scale requirements unambiguous, argue along any sequence with H/N→∞ and let all calculations below concern sufficiently late terms. This suffices for the asserted absolute threshold, since failure of every threshold would give a sequence of counterexamples with unbounded ratio. Put
    K=⌊log₃(√(H/a))⌋,   l=2·3^K−1,    G=⌈H(a/H)^{1/4}⌉,
    a₀=⌊(H+4+17l−G)/(34l+8)⌋,    v=l(2a₀−1),    A=a₀+2v.
Thus l=Θ(√(H/a)), a₀=Θ(√(aH)), v∼H/17, A∼2H/17, G=o(H), and a₀+Ka=o(G). In particular all old labels and lengths lie below a₀, and a₀>100a. The provisional count v consumes fewer than H/10 arms. Choose v actual arms, at most half (rounded down) at each owner. This is possible because Σ floor(H_i/2)≥(H−b)/2 where H_i is the multiplicity of owner i. Further choices from the same allowance are made below.

Temporarily plan the v arms on [a₀,A) as if all owners were zero, with the set of all heads a union of at most 2K+1 intervals. The labels and the differences separately cover that whole interval. Explicitly, for a remaining interval with left endpoint α and d₀=2α−1, take the lowest block of width d₀ and the highest three blocks of this width. Their centers, in ascending order, are d₀, V−d₀, V, V+d₀. Choose a permutation u↦π(u) of the centered integer offsets I=[−(d₀−1)/2,(d₀+1)/2) with u+π(u) also permuting I. For example with h₀=(d₀−1)/2 and i=u+h₀ take π(u)=((2i mod d₀)−i); this ranges over I and u+π(u)=(2i mod d₀)−h₀. Use arms with (head,tip) equal to
    (V+d₀+u+π(u), d₀+u),    (V−d₀+u+π(u), V+u).
The second differences are V+π(u), d₀−π(u). This removes 2d₀ arms and triples d₀ for the next interval. After K such stages, exactly 3^K(2a₀−1) arms remain, equal to the current d₀. Use the two remaining blocks with centers d₀,2d₀ as (2d₀+u+π(u),d₀+u). This is the t=0 reduction of 02_arms, recorded to make interval complexity explicit.

Order these v heads by increasing label x and the chosen real arm owners by decreasing label j. Their new first differences x−j are strictly increasing. Discard the entire planned arm whenever x−j does not lie in the original union of head intervals. There are at most (2K+1)a such arms, since within any head interval only the first a positions can be affected. Also discard one more surviving arm if necessary to leave an even number h of unplaced arms. Write D for the total number discarded. Discarded arms are available for the new placement, never omitted from the tree.

All retained first differences now lie in the original head intervals, all retained second differences in the complementary blocks. None collides with the old labels or differences in its own role. Thus we have distinct labels in [0,A) except a set I, and distinct lengths in [1,A) except a set Z, with
    p=|I|=|Z|=a₀−N₀+2D,     h=H−v+D,     d=2A−1.
Here p≥a, p=o(G), and
    h=4d+g,       g=G+O(l+D+1)∼G=o(d).
These identities follow by substituting for v,A and using H−v−4d=H+4+17l−(34l+8)a₀. Every positive nonmultiple of 16 below a₀ lies in I. All old and retained edges, including both edges of each retained arm, have both labels and lengths below A.

## 3. Main-band geometry and top vacancies

Among the h arms set aside
    b₀=2p−a
as special heads. Choose them from the unused quota of the half-allowance in §2, so that the other h−b₀ arms, called main, still include at least half of the total H_i at each owner. The allowance has room since v+b₀<H/10 eventually. Sort all main owners by decreasing label with repetitions. Put
    ℓ=(h−q+m)/2,   t=(h−q−m)/2,   s=t−d,   E=A+2h−q−p,
    B=A+ℓ−p,   J=A+t−p,   V=B+J−1.
The h arms on the remaining owners will occupy I∪[A,E) before the final R-gap insertion; q tips will be supplied only by that insertion. The target differences are Z∪[A,E). All heads will be at least B with first differences at least J. A second edge whose tip is below B must pay a difference at least J, and one whose tip is at least B must pay a difference below J.

Let u be the first main owner. Put main heads into two increasing bands:
    L₄=B+d,     N₄=2d+1+m−u+q+e−3b₀,
    L₇=L₄+N₄+s+b₀,     N₇=h−b₀−N₄=2s+u−e−1+2b₀.
Here a band begins at L_i and has length N_i; L₇+N₇=E. Assign owners in the sorted order. As in 02_macro §2, for a band with starting owner v its first differences fill [L_i−v,L_i+N_i) except v holes. A drop from owner c to c′ after j positions, including a terminal drop to zero, leaves exactly [L_i+j−c,L_i+j−c′). Write E₄,E₇ for the holes and w for the initial owner of the second band; |E₄|=u and |E₇|=w. Define e as the number of E₄ below 4.5d. This is determined by the first ⌊1.1d⌋ positions since L₄=3.5d+o(d), N₄=2d+o(d), and all owner labels are <a=o(d). There is no circularity.

We use exactly a tips from I on differences
    E₇ ∪ [L₇−2a,L₇−a−w).
The latter interval pads by a−w and lies below L₇−w. To see why E₇ is payable even with few zero owners, index its holes by j=0,…,w−1. In decreasing order these are
    z_j=E−1−r_j,     r_j=j + #{main owners with label ≤j}.
Indeed at the drop that skips j the suffix is exactly this multiset; all such owners occur in the second band. Each of the first i owners in the original order of §1 has label at most 256i. Since j<w, at least max(1,⌊j/256⌋) owners (including X) in that initial order have label ≤j. Their main multiplicities sum to at least max(1,⌊j/256⌋)·H/(2b) by the nonincreasing original multiplicity order. Hence r_j≥100(j+1) uniformly for sufficiently large H/N.

For each z_j successively choose y_j∈I with x_j=z_j+y_j in the second band, keeping both lists distinct. If z_j≥L₇, take y_j among positive nonmultiples of 16 up to min(r_j,4a). There are more than 2j such options, and previous choices of y and x exclude at most 2j. If z_j<L₇, the range from a to 4a works since z_j≥L₇−w, r_j≥N₇ and N₇≫4a. Again use nonmultiples of 16. For each padding difference choose y between 4a and 8a, excluding multiples of 16 and the used y and x. In each case y<a₀ guarantees vacancy, x lies in [L₇,E), and no first edge has changed.

## 4. Replacing the other holes with actual arms

Within the interval T₃=[B,L₄) select the b₀ special heads, assigning them their real owners in any order. Each is chosen to deal with one of the p−a remaining vacant labels y∈I or one of the p missing differences z∈Z:
* For a vacant y, choose a new head x and use y as its tip. Both its first difference x−j, at the actual owner j, and second difference x−y belong to Z₃=[J,L₄−u). They differ since y is vacant and j is occupied.
* For a missing difference z, choose a new head x and the tip y=x−z in T₃. Its first difference x−j belongs to Z₃, and its second difference is z.

Indeed take x anywhere between L₄−.4d and L₄−.3d. Since A=(d+1)/2, |B−J|=m=o(d), u<a=o(d), all stated inclusions follow, and the two labels x and x−z in the second case differ because z≥1. Greedily avoid all used T₃ labels and Z₃ differences in their respective roles: at most O(p)=o(d) choices are lost per step, as every expression in those roles is x minus a constant. This charges b₀+p positions of T₃ and b₀+p−a positions of Z₃. All the cut conditions are respected, including those for the old missing labels and differences.

For completeness the following interval widths account for all positions. Write
    b₁=d+m−u−b₀−p+a.
Starting at A, before removing any chosen positions, the label roles have widths
    T₁         T₂       T₃    H₄             H₅         T₆
    s+b₀−a+e  b₁+u−e   d     d−b₀−p+1       b₁+q+e     s+b₀,
followed by the second band of width N₇. T₁,T₂ together end at B, and H₄,H₅ form the first band. Split the second band in increasing order *after excluding* the a already used second-edge heads in §3 into
    H₇: s+b₀−a+u−e,      H₈: s+b₀−1.
The new difference roles before removals are
    Z₁=[A,A+d−b₀−p),   Z₂=[A+d−b₀−p,J),
    Z₃=[J,L₄−u),       Z₆=[L₄+N₄,L₇−w),
plus E₄,E₇. In particular Z₂ has width s+b₀, and Z₆ has s+b₀−a left after the padding. The old I and Z are already wholly covered.

Reserve q main heads at V+r, r∈Q, for the direct-leaf interval. They lie well inside H₅, since V=5d+o(d) and |r|=o(d). Use H₅−T₁ to pay each z of E₄ below 4.5d, H₇−T₂ for each other one, and reserve one negative arm H₄−T₆ of magnitude z₋∈Z₂ near 2d. These have Ω(d) choices at each step by the same interval overlaps as 02_macro §3, since only O(p+a+q)=o(d) positions are prescribed. For example the two positive types have nominal ranges [3d,5d] and [4d,6d], respectively, while the required values lie in [3.5d,4.5d] and [4.5d,5.5d] up to o(d). The remaining positive rows have equal counts within each triple:
    H₄,T₃,Z₁: d−b₀−p;        H₅,T₂,Z₃: b₁;
    H₇,T₁,Z₆: s+b₀−a;        H₈,T₆,Z₂: s+b₀−1.

## 5. Exact balance and completion

Let S be the sum of [A,E), U the sum of the h head labels including the b₀ specially placed heads, P₀ the sum of the h actual owner labels with multiplicity, W=qV−q/2 the sum of the reserved heads. The initial total defect (head sum minus tip sum minus difference sum) over the four residual rows is
    M=3U−2S−ΣI−ΣZ−P₀−W+2z₋.
In fact all current tip labels sum to S+ΣI−U and second differences to S+ΣZ−U+P₀. Each exceptional positive assignment has zero defect, and the one negative arm has defect −2z₋. Set z₋ between 1.99d and 2.01d in the residue class making M divisible by three.

We have M∼gd/2>0. To verify it, compare 3U−2S−W with the algebraic expression of 02_macro §3 at the same d,g,m,q,e,u, without any holes or special heads. The baseline bands have starts shifted by O(p), widths shifted by O(p), and all labels are O(d); the special heads and change in E also affect the sums by O(pd). Thus
    3U−2S−W=d(g/2−3e+3u−3)+O((g+q+m+a)²+pd).
One can equivalently substitute U=(h−b₀)L₄+binom(h−b₀,2)+(s+b₀)N₇+Σspecial x. Because a+p+q+m=o(g), g=o(d), ΣI+ΣZ=O(pd) and P₀≤ah, the asymptotic estimate follows.

Apply 02_macro §4 to the residual rows with perturbations O(g) instead of O(a). For clarity, first exchange H₄ heads just above L₄ with T₃ tips just below it to decrease the total head sum by M/3. For a head x at owner j moved to y, replace y−j by x−j in Z₃. Require y at distance ≥a from L₄, exclude all earlier prescribed roles and require the new first differences to be distinct. For each trade size in the window there are Ω(d) choices before O(g)=o(d) exclusions, since x−j is strictly increasing on the main band. Each trade reduces total row defect by three times the amount, leaving zero in sum. Every individual defect is O(gd): nominal row centers satisfy head center = tip center + difference center and the perturbations cover O(g) entries. Now use the four directed exchanges H₄/H₅, Z₁/Z₂, H₇/H₈, T₁/T₂ of the same lemma to cancel these defects individually; these have the same common boundaries up to o(d) and O(g) forbidden positions. In particular head exchanges at this step move only second-edge roles, not the first edges. Equal counts and the cut are preserved throughout.

In each resulting triple translate to x−id, jd−y, kd−z with (i,j,k) one of (4,3,1),(5,2,3),(7,1,6),(8,6,2). Each set is an interval of d centered integers up to O(g)=o(d) edits and contained in the allowed 1.01 enlargement, using the .001d exchange windows. The special arms in the interior of T₃ merely deleted entries; the old vacancies are no longer present. Total weight is zero in each triple. Apply 02_centered to get x=y+z exactly. Thus all current labels [0,E) and lengths [1,E) have been paid once; the only outstanding work is the q tips and the pending direct demands.

As in 02_macro §5 every edge crosses the label cut B precisely when its length is at least J. Shift labels ≥B upward by R. The missing labels and lengths are exactly B+[0,R) and J+[0,R). At each residual input z in §1, give the label B+z to the corresponding leaf. For a direct demand at j the length is J+z+m−j, and for a tip of V+r+R it is J+R−1−z+r. This completes the permutation. Append any deferred direct leaves at X at consecutive new largest labels. Every specified attachment appears, and all original vertices including the P named heads retain the labels of §1. This proves the theorem.

## 6. Replay scope

With 02_macro.py saved as macro.py, execute 02_freearms.py, Python 3.10+ with assertions. The test separates the initial hull insertion (84 trees, 4,440 assigned vertices), the disjoint raw-arm construction (16 bases, 216,144 arms, 536 discarded), and the later layer (44 compressed fixtures, 1,124 top vacancies and 42,628 special heads). The 40 larger label/length fixtures use synthetic near-complete incoming sets with nonmultiples of 16 vacant in the required prefix, and check partitions and moments directly before exchanges. Four additional small-parameter fixtures check all four adjusted residual rows, with 2,236,182 exchanges, using relaxed scale constants (small-rank synthetic cases need not have labels on multiples of 16; small input q uses the explicit fixture in 02_macro.py). They do not substitute for the transversal lemma or furnish a numerical threshold. They do not claim one fully expanded start-to-finish labeling at the asymptotic scale.
