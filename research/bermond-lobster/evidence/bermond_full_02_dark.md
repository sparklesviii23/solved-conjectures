# Unrestricted two-level attachments once the head count is linear

Lane 02, 14 December 2026. Internal proof candidate. No initial labeling. No novelty claim. This is not a proof for all lobsters: the ratio of the head count to the size of the retained tree can be small. No constants here are meant to be practical.

**Theorem A.** Fix α∈(0,1]. Start from ANY tree T on n≥2 vertices, add N new heads at arbitrary old vertices, each with an arbitrary positive number of new leaf children. Also add arbitrary new direct leaves at the old vertices. If N≥C(α)n and at least αN heads are wide (width, i.e. number of children, at least two), the resulting tree is graceful in the ordinary sense.

**Theorem B.** In fact N≥C n suffices without the width condition, for an absolute C. Write H,W for the numbers of width-one and wide heads. By 02_freearms it suffices that H≥C₀(n+W). Otherwise N<C₀ n+(C₀+1)W, so if N≥2C₀ n apply A with α=1/(2C₀+2). In particular a counterexample lobster cannot have arbitrarily many genuine heads per spine vertex on average.

A uses 04_mortar and no other matching theorem. The proof is asymptotic: take any sequence with fixed α and N/n→∞. The construction below holds eventually along every such sequence, which proves existence of the uniform constant by contradiction. Constants implicit in O and o may depend on α. Integer intervals are half-open unless indicated otherwise.

## 1. Two rank bands and child assignment

Take two bands HIGH and LOW, each with ranks 0,…,L−1. The high rank j will mean label 2L+R−1−j, low rank j label j, where R children and direct leaves remain to be assigned after a specified set of actual children has been promoted to these bands. A same-band edge pays its absolute rank difference (internal score 1…L−1); a cross-band edge pays its rank sum (crossing score 0…L−1, meaning length 2L+R−1 minus that score). We will fill all ranks and scores once.

Let D_j,C_j be remaining leaf demands at high and low j respectively, including all original direct-leaf demands. For the inside labels L+x and lengths L+R−1−y, x,y∈[0,R), these require y=x+j or y=R−1−x+j respectively. Apply 04_mortar to
    D₀+1, C₀, D₁, C₁, …, D_{L−1}, C_{L−1}.
Indeed in the augmented instance on [0,R+1), F_{2j}(x)=x+j, F_{2j+1}(x)=R−x+j+1. Output 0 forces input 0 at the first owner. Delete it and lower all other inputs and outputs by one. The sufficient hypotheses are that this word belongs to
    (P* Z⁶ 0 Z)* P* Z⁶,     P≥1, Z≥2 independently,
and that
    Φ=Σ j(D_j+C_j) + (ΣD_j)(ΣC_j) ≡0 modulo 2.
The formula is exactly the augmented scalar since the total of the unaugmented word is R.

Every old vertex will be high at rank mk for a nonnegative integer k and an even integer m. A standard high head at x>mk pays internal score x−mk; a low head at x pays crossing score x+mk. Only the used ranks and scores, not the widths, matter to these payments.

## 2. Early rich owners and forbidden windows

Set
    m = least power of 2 ≥2²²/α,    δ=α/(10⁷m),    a=1024n,    M=10⁸m.
If some head has odd width, put ONE such head aside for a later insertion (σ=1); otherwise σ=0. Use counts after removing this head in the following selection. Call a nonempty old owner good if W_i≥αN_i/2, where W_i counts wide heads there and N_i counts its heads. These good owners supply at least αN/2−1 wide heads. In decreasing W_i order take the shortest good prefix reaching 100δN wide heads; let r*≥1 be its length. Call its first owner X and its last the pivot. Owners of the prefix strictly before the pivot have altogether <200δN/α heads.

Put X at k=0. For 1<i<r* put owner i at k<64i, and if r*>1 put the pivot in [128r*,192r*). Put all other old vertices in [256n,512n). Denote the pivot coordinate by k₀, possibly 0. We require all k distinct and all edge differences |k−k′| distinct. Also, set
    W_j=2^j,    J=min{j: W_j≥a},    S_j=M W_j,    0≤j≤J.
Require that neither the old k nor old differences hit any closed window
    [S_j−W_j, S_j+(4m+2)W_j].
In fact exclude [0.999 S_j,1.001 S_j] for labels.

Here are details of the greedy choice. Insert prefix owners in order, then the other vertices. After each request keep assigned all branch points of the minimal subtree spanning requests so far. If a new requested point lies off the old hull, first assign its attachment point on that hull if not yet assigned; it then has at most two earlier neighbors as unassigned points in the hull have hull-degree at most two. The requested vertex itself has at most one earlier neighbor off the hull, or at most two on the hull. If an inserted branch point is a future prescribed owner use its own interval at insertion time. Through request i among prefix owners there are ≤2i−1 assigned vertices. Thus when a prefix owner of ordinal i is assigned there are at most 2i−2 assigned, and always fewer than n. With s previous vertices, distinctness including the one possible midpoint tie excludes ≤5s+1 candidates. For a candidate range with upper bound K, inflated label windows exclude <.01K candidates in [0,K), by geometric summation (no window at all unless K≥.999M). For an earlier neighbor c>2000K its distance from the narrow forbidden windows exceeds K by its own inflated exclusion: relative gap ≥(.001−(4m+2)/M)/1.001. For c≤2000K each window contributes at most twice its integer length in exclusions, limited to windows meeting [0,2001K]; by the same geometric sum this excludes <.001K per neighbor. All intervals have enough candidates. This also handles a future prefix owner already inserted at an earlier stage.

For each j∈[0,a] the total wide stock of prefix owners with k≤j is ω(j+1) uniformly: there are at least min(r*,max(1,⌊j/192⌋)) initial owners there, whose aggregate is at least that fraction of 100δN by decreasing order, and r*≤n. This notation means the minimum of the stock divided by j+1 tends to infinity. The same is true using either of two halves of each stock (round to integers). Keep one half for initial assignments, the other for terminal assignments.

## 3. Scheduling ordinary heads

Let L=mD. The high lane r uses ranks x=mt+r and the low lane r uses ranks x=L−1−(mt+r), t∈[0,D), r=0,…,m−1. A head of owner k uses the same lane and time t−k in its score band. Within each uninterrupted piece of a lane, schedule k in nonincreasing order, so that scores increase strictly in local time. A jump to a new piece with at least k_new skipped times also preserves disjointness.

Write Δ=⌊δD⌋, T=D−25Δ. The following static unoccupied times have count C_s=O_m(a) over all lanes, independent of D for all sufficiently large D/a. Unoccupied for now means unavailable to ordinary heads, including the old vertices' own places.

1. In every lane except high 0 skip [S_j+4rW_j,S_j+(4r+1)W_j) for each j=0,…,J. Use only X before the first skip. Between the j-th and (j+1)-st skips use only wide prefix heads of k≤W_j.
2. In high lane 0 leave everything below S_J unoccupied EXCEPT the intervals [S_j,S_j+(4m+1)W_j) for j<J. In each such interval schedule wide prefix heads of k≤W_j. Their ranks divided by m and internal scores divided by m stay in the corresponding forbidden window. All old slots and old internal scores are thus respected, including exclusion of internal score zero. From S_J onward high lane 0 is ordinary, with first possible score time ≥S_J−a>a.
3. Every lane skips a transition interval of width a starting at
    P_r=20Δ−4ar (high),   P_r=20Δ+4ar (low).
The special high lane 256 also skips [T−a,T).
4. In addition to these static skips, high lanes b=101, b′=140 each skip an interval starting at 3Δ, of lengths d_b,d_{b′}. Choose
    D=⌈(N−σ+C_s)/(2m−2δ)⌉,
and split 2mD−N+σ−C_s as equally as possible into d_b,d_{b′}. Each is Δ+O(m), so positive and ≫a. These are the dark intervals.

Thus D∼N/(2m−2δ), Δ/a→∞, all listed separations hold eventually, and there are exactly N−σ ordinary head positions. In particular the definition is not circular: C_s can be evaluated as the sum of the listed disjoint static counts, before placing the moving intervals.

Fill the bounded-k staircase pieces in (1)–(2) using the designated first halves. Cumulative demand through the pieces bounded by W_j, including the first X-only pieces, is O_m(W_j) (for j<J), hence fits by §2. Sort each piece as stated. Fill terminal times [T,D) on every lane using only the designated second halves. Take the smallest k first, distribute cyclically across all 2m lanes, and sort each lane's tail in decreasing k. Demand is 50mΔ∼25δN/(1−δ/m), less than the available ≥50δN−n. On EACH tail, the number with k≤j is ω(j+1) uniformly for 0≤j≤a, by §2 and tail length ≫a.

Between the staircase and the transition require all ordinary heads to be wide. The payload, after the transition and before T, is unrestricted in width except that both bands at physical residues within 50 (cyclically modulo m) of 0, 256, 512 are permanently wide on their ordinary positions, except high 256 itself. Physical residue means x mod m, hence m−1−r in the low band. Fill the required wide positions first, using only k≥k₀ in the permanent payload (excluding smaller k there loses <100δN wide heads): all pre-transition and tail positions together use <50δN+O_m(a), and the permanent payload restrictions use <1000N/m. There is ample wide stock. Put every remaining head of k<k₀ in the payload of high 256; there are <200δN/α<.01D of them, by §2. Fill remaining payload arbitrarily, then sort each lane's payload in nonincreasing k. The jump from payload to tail is legal without a skip everywhere except possibly high 256 as all tail k≤k₀; the special skip there handles it. After the last staircase skip and dark skip, and at each transition, a new k≤a is allowed. These checks prove score distinctness. In particular for every occupied high x∈(0,mΔ], its score s=x−mk satisfies .99x≤s≤x: in the first pieces k=0, then k≤W_j at times at least M W_j, and after the final skip k≤a≤W_J. Moreover internal scores 1,…,m−1 occur.

Record two spacing facts about the current quotas, temporarily counting old ranks and blanks as possible exceptions and every ordinary head as still having its full width. All exceptions other than high 0 are mutually separated by at least 20 in physical rank, each has the preceding six and following one entries in the alternating word wide, and the last six entries are wide. Here and below high 0 is protected by augmentation. To see this:
* At early times the only vulnerable residue outside the protected windows is high 0, and inside its protected windows the high skips for different r have disjoint time intervals with buffers (also from each end of the window). At j=J high 0 has already resumed by the first positive-r skip. At low top ranks the staggered skips including r=0 are similarly separated. Opposite ranks are in wide tails. This includes all old positions. In each of these early regions the number of exceptional ranks in any contiguous interval of length l is O(1)+O(l/m) with an absolute small constant: at most one per time t.
* The two dark lanes are spaced by 39; their neighborhood is wide elsewhere. High transition gaps are separated in time by 4a. The three preceding high ranks are on lanes switching later or permanent wraparound lanes whose skips have already ended. For a low transition, preceding physical low ranks instead have larger r, hence switch later, or are permanent wraparound lanes. The opposite band is in its wide tail. The extra gap in high 256 has permanent rich neighbors in both bands. None of these assertions requires width in the general payload.
Thus the word has the desired isolation. We will protect it when repairing scores.

## 4. The outstanding lists and their small end

For each dark lane b reserve
    U_b={mt+b : 3Δ≤t<3Δ+d_b−a}.
Each member is both an unused high label rank and a missing internal score: later heads cannot shift back that far, earlier heads shift toward smaller times. Write U_* for the union. Outside U_* list all unused ranks A (band specified and excluding old labels) and all missing scores B (type specified). Their counts agree because the ordinary partial tree is connected, and are O_m(a) since only the final a times of each dark gap remain in the lists.

Give an internal score B capacity L−1−B, and a crossing score B capacity B. All capacities <mΔ occur at the sorted terminal tails. In any lane measure time backwards from D−1. First-edge scores then occupy indices i+k_i in that coordinate, where k_i is nondecreasing over the tail, from i=0. Missing indices in the first Δ times are exactly the applicable terms
    j + #{i in the tail : k_i≤j},    0≤j<max_tail k.
Indeed each step of k skips the corresponding index, and scores before the tail cannot reach these times. Actual capacity is m times that index plus an offset in [0,m). Consequently minimum capacity among these deficits tends to infinity whenever any exist, their total is ≤2ma, and the number of them with capacity ≤x is o(x) uniformly for positive x, by the tail lower bound from §3 and fixed m.

Pair scores of capacity <mΔ with distinct unoccupied A of high lane 0 at early times t<S_J. There are enough since S_J−Σ_{j<J}(4m+1)W_j−n>2ma. Pair the other missing scores and ranks arbitrarily. In particular a remaining A can only be at early high ranks O_m(a), low ranks within O_m(a) of L, the high final dark slivers near 4mΔ, high or low transitions near 20mΔ or L−20mΔ respectively, or the special high skip near L−25mΔ. Here “near” allows additive O_m(a).

## 5. Repair trades

Process these pairs in increasing capacity. For a pair (A,B) put l=min(mΔ,capacity(B)). Choose an ordinary wide high head of rank x∈[.6l,.7l], owner k and current score s=x−mk. We will relocate it to an unused dark rank U with V=U−mk also dark in that lane. Use the vacated x as a child paying B, with parent
    e = high x+B   (internal),    or   low B−x   (crossing).
Use A as a child paying the lost score s, with parent d of A's own band at
    d=A+s for early high, final dark slivers, special high 256 gap, or low transition;
    d=A−s for low top or high transition.
For tiny capacities (<mΔ) only early high A occurs. These are real child slots of the donors, not new edges added to the requested tree. At U the relocated head pays V. If k>0, use V as a child of high U+V, paying internal U. If k=0 then U=V and no such child is needed. Thus in the dark part the labels and internal scores consumed are identical as sets.

Here are full availability details. Keep x,d,e at least 10 physical ranks away from all starting possible exceptions in either column (including high 0), from both ends of the bands, and from any earlier x,d,e. Also require d and e at least 10 away from the current x; they need not be separated from each other. Use only currently wide donors. If d=e as a physical vertex, its loss of two children may create another vacancy, so in this case require wide neighborhoods in both bands. In the large-capacity case force e mod m =512, so it is away from dark ranks and their later donors (residues 202 and 280) and has permanently wide neighborhoods outside initial exceptions. No x or d comes near the later dark donors, as is also clear from the ranges below.

For tiny capacity l the locations x,d are in the early wide region, e is either high within l of the top or low within l of zero. In detail, d=A+s≤O_m(a)+.7l<mΔ, e=L−1−l+x or l−x. All are at least .29l−1 from the relevant endpoints. If e is a low donor it is below x by ≥.2l. For the high d, d−x=A−mk is a nonzero multiple of m since the paired early A is a vacant multiple of m. In the indicated regions potential exceptions have density ≤1/m per time unit in rank coordinates up to a bounded endpoint error as established in §3. Each map x↦x,d,e is injective where defined, by score distinctness. Thus eliminating neighborhoods of these exceptions in either column for all three maps costs <.01l+O(1) ranks (one may bound it by 1000(l/m+2)). Previously chosen neighborhoods remove o(l) more by §4. Both bands around the chosen x,d,e are wide, so even a double debit is harmless.

For l=mΔ, x is still in an early wide region. In all cases e is ≥.3l−1 from the band endpoints, with wide neighborhood by the residue condition after excluding initial exceptions. If internal, e−x=B≥m. If crossing, to keep e away from x remove at most 21 further candidates. For d, the specified sign always moves a distance between .594l and .7l into a wide zone in its OWN column: from either initial region, from the high dark sliver to beyond the dark gaps, from a transition to its pre-transition region, or from the special gap into the high wide tail. These estimates are uniform despite shifts O_m(a)=o(l). All d are far from x except possibly for early high A. There d−x=A−mk cannot be small: in lane 0 it is a nonzero multiple of m, and for other early high skips the entire skipped time interval lies inside the inflated old-label exclusions, with margin greater than 10 physical ranks (S_j≥M). Every d and x is far from the entire dark and doubled-dark regions after the indicated shifts. Restricting e to the chosen residue leaves ≥.09l/m candidates initially. All non-dark exceptions and previous trades cost only O_m(a)=o(l/m), again by injectivity of the three maps. This proves existence for all trades. If d,e are close but not identical, both still retain positive quota; if identical their neighborhood was protected.

Finally choose the U's in either dark lane. There are Θ(Δ) choices, only O_m(a) trades and at most a times lost at the lower end to ensure V dark. Require both U,V previously unused, and all U+V for k>0 distinct. Each prior condition eliminates at most a constant number per earlier trade. The deferred head, if any, can now be inserted in exactly this manner at a U of EITHER parity, with no x,d,e trade: its old slot and score did not exist. All unused dark ranks U are themselves made children of high 2U paying U. Every donor U+V or 2U is an occupied original wide head at a physical rank in [6mΔ,9mΔ], of residue 202 or 280. No earlier repair touched this neighborhood. Each such donor is used at most twice (once of each kind), and distinct such donor ranks are spaced by ≥20. Their neighborhoods in both columns are wide. The dark ranks themselves, whether relocated heads or children, are already protected exceptions. This finishes the word check, including the final six rich entries.

## 6. Parity and conclusion

Each promoted child has parent rank congruent to the sum of its own rank and its paid score mod 2. The sum of all ranks and all scores is even (two copies of each positive rank), old ranks and differences are even, and each first head edge has the parity of its head rank. Hence the total rank of parents debited by promotions, with multiplicity, is even. Likewise the number of low parents debited is even: the numbers of low slots and crossing scores are equal, all old vertices are high and first head edges are crossing exactly for low heads. Old direct leaves contribute no odd ranks and no low demands. The scalar in §1 therefore reduces to
    Φ ≡ Σ_{heads of odd width} (rank + [R even][low])   (mod 2).
If there are none, this vanishes identically. Otherwise all terms except the deferred head are already fixed, and R is determined by the final band sizes, not the choices. Choosing the deferred high head in one of the two opposite-parity dark lanes sets Φ=0. No tentative parity choice changes any other head rank. Apply §1 to assign the remaining children and direct leaves. All edges now have exactly the differences from 1 through the order minus one, proving the theorem.

## 7. Companion replay

02_dark.py is a compressed check of the rank/score trades and the exact 04_mortar interface for four stress profiles. It uses m=64, scaled down spacing, an explicit small old injection and prescribed sorted lane runs instead of the asymptotic stock-selection bound, to test the construction separately from the enormous sufficient constants. Both full-width and mixed-width cases occur. The compact checks use ordinary first-edge intervals, exact exceptional ranks, actual promoted-child debts and the final uncompressed grammar conditions at the individual exceptional ranks. They do not enumerate all middle matchings or claim that all possible profiles were tested. Totals: 20,448 explicit rank/score repairs including 768 small-capacity cases; 881,596 dark positions; 902,042 promotions in all; 16,939 nonzero-shift dark relocations; no failure. The other large numbers printed by the replay are interval sizes, not counts of edges traversed individually.
