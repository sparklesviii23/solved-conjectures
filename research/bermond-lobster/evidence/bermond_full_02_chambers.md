# Pairing arbitrarily many owners across two long label intervals

Research proof candidate, 14 December 2026. Uses lane 04's two-ended chain transfer and one-sided vacancy lemma. This is not a solution of the full lobster conjecture. No priority claim.

**Statement.** Start with an arbitrary tree T of order n≥2. Attach any positive-width heads to its vertices: a head is a new neighbor of an old vertex, with an arbitrary positive number of its own new pendant children. Also add arbitrarily many direct leaves at any old vertex. There is an absolute constant C such that the result is graceful if some vertex P receives ≥Cn⁵(1+log(n+1))⁴ heads with at least two children. No other owner's widths, head counts or relative sizes are restricted.

**Consequently**, for another absolute C′ the same conclusion follows without any width or site hypothesis when the total number of heads is at least

    C′ n⁷ (1+log(n+1))⁶.

Indeed if the first statement does not apply, the number of heads with width ≥2 is below Cn⁶(1+log(n+1))⁴, and 02_nestedarms applies to the remaining one-child heads with b≤n. No assumption of an existing graceful labeling of T is imposed. The thresholds here are asymptotic because of 02_rootarms, 02_tune and 02_nestedarms. The two-owner case motivates the construction, but the number of owners below need not be bounded.

## 1. Keep old sites on a small scale

Call a width rich if it is at least two. We may choose P with the largest number p₀ of rich heads. Write L₀=1+log(n+1). We are done already by 02_nestedarms if the total number of heads exceeds

    C₁ n² L₀² p₀

for a suitable absolute C₁, since there are at most np₀ rich heads. Otherwise set A=⌈Λn²L₀²⌉ with Λ a sufficiently large absolute constant compared with C₁, also large enough for 02_rootarms. Constants in the hypothesis are chosen after Λ.

Use A actual rich P heads with just one child each in 02_rootarms to give T a graceful labeling on [0,f₀), f₀=O(A), with P at zero. Delay any of their omitted children as direct demands on the heads. For each old vertex i≠P let kᵢ be 512 times its current label, so 512≤kᵢ<512f₀ and kᵢ is a multiple of 512. Importantly kᵢ≥A: in 02_rootarms §1 the old nonroot ranks are within 4(n−1) of .75d or 1.75d, where d=4A/13+O(n), so this follows for Λ sufficiently large. Those old ranks do not move in the exchanges.

If there are qᵢ additional heads at i, set Qᵢ=floor(qᵢ/2). Retain 2Qᵢ heads for a large chamber at i provided

    Qᵢ ≥ 100 kᵢ².

Otherwise retain none, setting Qᵢ=0. Treat all the heads not retained at non-P sites as old leaves, with their own full child counts delayed as direct demands. There are O(nA²) such leaves. By 02_tune these attachments can be made using O(nA²) more actual P heads temporarily carrying one child, without changing the previous labels. Again postpone the omitted children. This produces a graceful seed of order f=O(nA²), still with P at zero and the specified old labels kᵢ/512. Only the initial scale f₀, not f, bounds kᵢ.

In what follows i ranges over the retained groups in any fixed order. Put

    Q=ΣQᵢ,  K=Σ(kᵢ−8),  S=Σkᵢ².

The remaining P heads number p, including arbitrarily many rich heads compared with nA² by the hypothesis. Any other P heads may have width one. Let ε=1 when all p widths are odd, zero otherwise. Choose N,r by

    2N+r=f+p+2Q+2K+2ε,      r∈{0,1}.

Thus N−Q and the available rich P supply are as large as needed compared to f+S+nA². More precisely p and its rich supply are ≥.9p₀ (after subtracting the O(nA²) spent heads). We will also need
    Σ 8Qᵢ/(kᵢ−8) ≤ 8C₁ n² L₀² p₀/(A−8)<.001p₀.
The eight reserved empty residues per chamber below will cost this much order up to bounded additive terms. Use [0,N) as the high ranks and [0,N+r) as the low ranks.

## 2. The desired core identities

All vertices of the seed occupy the high ranks 512 times their seed labels. Each high-high or low-low edge is to pay its absolute rank difference, and each low-high edge its rank sum. The core will occupy all high and low ranks. It is required to give precisely

    internal differences 1,…,N−1,
    crossing sums 0,…,N+r−1.

The seed edges already give all its nonzero high ranks as internal differences. In a slot assigned to an ordinary P head, the first edge pays exactly its own rank (an internal difference if high, a crossing sum if low). All other vertices needed beyond the seed and the heads will be children promoted from P heads.

When ε=1 take one rich P head at high rank a+b with children at high a,b where

    a=512f+128,    b=512f+256 or 512f+257.

Their three differences are these three ranks. The parent retains a positive demand because its original width is odd and at least three. This is the only optional small packet.

## 3. One chamber per large nonanchor

Let k*=max({512}∪{kᵢ}). Define

    Bᵢ=73+(10k*²)+4096(Σ_{ℓ<i} kℓ + Σ_{ℓ≤i} kℓ) + θᵢ,

where θᵢ∈{0,1} is selectable. Choose the first Yᵢ at the smallest integer above 4096(f+1)+max Bᵢ+1024K (empty maximum zero), using the same value for all trials (use the upper bounds at θ=1). For a fixed i abbreviate k=kᵢ, L=Qᵢ, B=Bᵢ, Y=Yᵢ. Write L−3968=(k−8)m+u, 0≤u<k−8, and set

    Z=Y+B+mk.
    yⱼ=Y+j(k−1),          wⱼ=Z+j(k+1),     0≤j<k−8.

We match the list of high starts in this order and the list of low terminals in a different order. The following fixed-size permutation alphabet merely enforces wide spacing. Temporarily include j=k−8,…,k−1. Write j=128h+t, 0≤t<128. Set

    σ(j)=128h+((119−t) mod 128),         λⱼ=4(t+128[j≥k/2])−510.

Thus σ permutes the k indices, preserving the final eight as a set. The λⱼ sum to zero with the final eight summing to 3968. Now omit those eight and put

    δⱼ=σ(j)−j−λⱼ+[j≥k−8−u],
    mⱼ=m+δⱼ,
    dⱼ=w_{σ(j)}−yⱼ−mⱼ k
       =B+j+σ(j)+k(λⱼ−[j≥k−8−u]).

The mⱼ are positive and sum to L, since Σ(σ(j)−j−λⱼ)=3968 after the omission. The dⱼ lie within 512k of B. All dⱼ in a chamber equal 64+θᵢ modulo 128, as j+σ(j)≡119. They are distinct. Indeed j+σ(j) equals 256h+119 (t<120) or 256h+247 (t≥120). If two such sums agree modulo k, the indices belong to the same block h or two blocks in different halves. Within either possibility unequal indices have different ordered pairs (t,[j≥k/2]), so the λ values differ by at least four. This more than offsets a possible unit perturbation and a carry of at most one. Thus the spacing is at least 128 per chamber.

The step between consecutive B values is at least 4096(k_prev+k_next)−1, giving spacing ≥128 between chambers as well. All dⱼ lie beyond rank ten and well before the first Yᵢ. Moreover all shifted low indices dⱼ−r have residues in {63,64,65} modulo 128, avoiding the old or optional high marks by at least 62 in pair index (the positive and negative nearest residues both have this separation).

In this chamber assign mⱼ high and mⱼ low heads owned by i, separately for each j:

    high yⱼ+k,…,yⱼ+mⱼ k=zⱼ,          in steps of k;
    low  vⱼ=yⱼ+dⱼ,…,w_{σ(j)}−k,            in steps of k.

Use a rich P head at low dⱼ. Give it two children, one at high yⱼ and one at low w_{σ(j)}. This is possible regardless of its width beyond two. The high first edges give the internal differences yⱼ,…,zⱼ−k, and the low first edges give crossing sums vⱼ+k,…,w_{σ(j)}. The two missing values are restored exactly by

    w_{σ(j)}−dⱼ=zⱼ,      yⱼ+dⱼ=vⱼ.

The P parent's first edge still supplies dⱼ. These calculations use every occupied positive high rank and low rank exactly once as required. Distinct chains are disjoint by the residues −j on the high side and σ(j) on the low side, up to their respective common offsets. This is the two-ended exchange of 04, simultaneously placed at many initial owners. In particular no positive lower width bound beyond one is being imposed at i.

Choose the next Y to be greater than the previous maximum wⱼ by 200, using the worst case θ=1. All required positions fit, since each chamber with its margin has length at most L+8L/(k−8)+B+2k²+220, and the Bᵢ are O(A²) since K=O(nA). The end of the last chamber, or the first Y scale if none, is at most Q+.001p₀+O(nA²). Fill all unused slots by actual P heads. Their count is exact by the formula for 2N+r: the only promotions were the 2K children at yⱼ,wⱼ and the optional 2ε children. The following sections specify where to place rich P widths.

## 4. Deferred leaf assignment and rank reserves

Let D_j denote the remaining direct quota at high rank j. It includes all postponed children at applicable high sites. Let C_j be the analogous count at low j. The vertex at low zero is always an unspent P head. Use 04_mixed §3's placement: when r=1, leave its C₀ children exterior. Put C′_j=C_{j+r} and R=ΣD+ΣC′, M=N+r+R. Give high j label M+N−1−j, low j label j. The internal differences are 1,…,N−1 and the crossing lengths N+R,…,M+N−1 by §2. Exterior children fill both labels and differences [M+N,M+N+C₀) when r=1.

The remaining labels and lengths can be written as N+r+x and N+R−1−y respectively, with 0≤x,y<R. A direct leaf at high j requires y=x+j; a low child at j+r requires y=R−1−x+j. Equivalently solve the standard F assignment on the word

    (D₀+1,C′₀,D₁,C′₁,…,D_{N−1},C′_{N−1}).

The extra forced pair (input zero, owner zero, output zero) disappears on lowering the remaining inputs and outputs by one. The scalar is

    Φ=Σ j(D_j+C′_j)+(ΣD)(ΣC′) ≡0 mod 2.

This follows by summing y−x; the product (ΣC′)(ΣC′−1) is even.

Keep all ordinary P slots rich through 100 beyond the final chamber, and keep the last 100 ranks of both columns rich, with arbitrary additional P widths filling the positive region between. The number of rich P slots required by these rules is at most .002p₀+O(nA²): the initial portions through the final chamber total at most 2Q+.002p₀+O(nA²) slots, already including all 2Q foreign heads. Require the designated donor parents to be rich as well. We can reserve any two P widths at two consecutive ordinary low ranks in the positive region, for example N−200+r and N−199+r, leaving ample rich reserve. Here and below the absolute constant in the premise is chosen to allow all these demands. Because the low donors lose two children and the optional high parent loses two, their residual quotas are treated separately from ordinary P quotas.

## 5. The aperture conditions

The initial region has positive first two entries and rich following six. Further nonrich entries before the first chamber can occur on high only at old multiples of 512 and the optional a,b,a+b, spaced by at least four. On low they can occur only at the dⱼ−r. The high and low exceptional positions together have index spacing at least 62 in pair indices by §3 and the optional packet formula. The first pair is positive (D₀ augmented) and the final 100 pairs are rich.

For each chamber, in the first region around the yⱼ, all C′ are rich. In fact the first low position vⱼ is at least Y+B−512k and the last high opening is at most Y+(k−1)². The D are positive except precisely for the vacancies yⱼ, separated by k−1≥7 ranks. For each j and 1≤ℓ≤8 the entry D at yⱼ−ℓ is rich: it has the residue of y_{j+ℓ} and equals y_{j+ℓ}−ℓk, before that chain starts. If j+ℓ≥k−8 this residue was omitted entirely.

Dually, around the low vacancies wⱼ−r, all D are rich. The last high-chain endpoint is at most Y+mk+(k−1)²+638k, while w₀−r≥Y+B+mk−1. The C′ are positive except precisely at these vacancies, spaced by k+1. For j≥ℓ, 1≤ℓ≤8 the low rank wⱼ−ℓ equals w_{j−ℓ}+ℓk, after that chain ended. For j<ℓ the residue of wⱼ−ℓ is one of the omitted eight. Thus C′ at wⱼ−r−ℓ is rich for every j and 1≤ℓ≤8. Between the two regions all quotas are positive; just after the last high vacancy the following letter C′ is rich, and for many ranks before the first low vacancy D is rich. The chambers are separated from one another by at least 100 consecutive rich ranks in both columns. None of these conclusions presupposes a wide non-P head.

This verifies a stronger aperture than is necessary for 04_mortar: the canonical word is positive except for isolated zeros, each preceded by at least six consecutive rich letters and followed immediately by a rich letter, and the word ends in at least six rich letters after any such neighbor. In detail, the eight same-column positions immediately preceding a chamber vacancy and the intervening entries of the opposite column are rich. On a high vacancy the immediately following letter is in the low column; on a low vacancy it is in the high column of the next pair. All earlier exceptions have separation at least 62 pairs. Apply 04_mortar to the augmented word, with
    F_{2j}(x)=x+j,    F_{2j+1}(x)=(R+1)−1−x+j+1.
Only F₀ on input zero can pay output zero; thus the deletion in §4 is valid. The lemma's scalar is Φ mod 2: each C′ contributes j+1+R+2≡j+1+R, and (1+R)ΣC′≡(ΣD)(ΣC′).

## 6. Forcing the scalar

There are three cases for the remaining P widths.

* When both parities occur choose two opposite parities at the consecutive low positions in the positive reserve. Swapping them changes Φ by one.
* If all are odd, use the two b choices in the optional packet. Keep everything fixed except that b,a+b move up one and the ordinary P heads at the destination slots move to the vacated slots. The special parent retains odd quota. Relative to a background of odd P widths, only the zero at b changes parity contribution, so Φ changes by one.
* If all are even, those used at the dⱼ also have even residual quota. In any chamber whose foreign widths have both parities, put opposite parities on two consecutive high ranks of that chamber, and compare a swap. The interval [Y+k²+1,Y+mk−650k) consists entirely of high foreign heads except for eight omitted residues modulo k: the first occurrence in every retained residue is below its left boundary and the last occurrence above its right boundary. In particular there are two consecutive high foreign heads there. Thus this comparison is possible and preserves all aperture tests.

It remains in the last case to consider chambers with a common width parity within each. In an odd-width chamber, each of its L high ranks and L low ranks is odd in weight. Pair the high position yⱼ+tk with the low position yⱼ+dⱼ+(t−1)k for 1≤t≤mⱼ. Since k is even, dⱼ has parity B+1 since j+σ(j) is odd, so the combined rank contribution in Φ is L(B+1−r) modulo two. If L is odd for some such chamber, change θᵢ to move all dⱼ and low positions there by one, including their donor-parent positions. No column total changes, as we may move the same widths to their new roles, and this toggles Φ. If every odd-width chamber has even L, all their rank contributions are even, ΣC′ is even, and old direct weights lie only at even high ranks. Thus Φ=0 without a change.

This establishes a valid scalar-compatible trial. Given the aperture implication of §5, the required labeling follows.


## 7. Replay scope

Run 02_chambers.py with standard Python 3.10+ and assertions enabled. The compact mode exercises 80 trial layouts, 1,233,536 paired chains, in groups of one to fifteen distinct old ranks. It checks both endpoint identities, disjointness by residue, the donor spacing, each guarded predecessor, extent and column parity arithmetic. Some lengths exceed 10³⁰; they are checked in arithmetic progression form, not by enumerating the sites.

With --dense it also constructs the full quota arrays on a seed edge, checking the occupied progressions by stride assignment and the six-predecessor and successor conditions at all actual vacancies. Both exterior cases are used. Codes X, O, F, T, E, U denote respectively mixed P, all-odd P, all-even P with mixed foreign, with odd L and odd foreign, with even foreign, and with even L and odd foreign. In all tests of the first four types the two trials have different scalar; in each of the latter two the scalar is zero. The 20 quota boards have 1,557,926,190 core edges in aggregate and 28,232 actual vacancies. No assertion that every one of those edges was individually evaluated is intended: the edge intervals are checked by progression arithmetic, the arrays only check the slots and quotas. These checks do not test the asymptotic seed theorems, nor replace the finite word proof of 04_mortar.
