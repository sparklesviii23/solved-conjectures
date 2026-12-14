# Gordon game: any prescribed pair of colors from a bounded prefix

Private research checkpoint, 14 Dec 2026. This is a positive forcing lemma for arbitrary play, not an outcome theorem for Isbell's conjecture.

**Theorem.** For each t there exist constants p₀(t), R(t). In the additive Gordon game on F_p at any position with t visited vertices (including the initial one), prescribe any two distinct nonzero colors a,b. If p>p₀(t), either player, when it is that player's turn, can force at least one of a,b to have been spent within R(t) further moves. The constants are uniform in the prefix and the colors. One may also prescribe the pair partway through play.

Throughout, use ordinary positions; the starting V₀,T₀ are the sets of visited vertices and used colors respectively, the latter including zero. Assume neither target is already spent. A round starts at x with the designated player's turn. They take a target whenever possible, or else play to y. The opponent plays to z, which is the next start. Avoidance requires

    z+a, z+b already visited.                                (1)

In particular both parents of a new start must precede it in the visit order. We work by contradiction against a fixed opponent strategy avoiding the targets for the entire stated horizon; all statements about random choices may be conditioned on the past. A path contradicting each putative avoidance strategy suffices by finiteness and perfect information. We always take p sufficiently large compared to all fixed move counts, so the ordinary game cannot run out.

## 1. Two sets of rays

If no equality ja=kb with 1≤j,k≤t exists, the short triangle argument in dec14-gordon-cone03.md §§1–2 already proves the theorem. Otherwise scale and interchange the colors to write, in the field,

    M=lcm(1,…,t),   a=Mm,   b=Mn,    1≤m<n≤t, gcd(m,n)=1.

Write B=Mt, g=b−a≥M. Define

    K={Δ : jΔ=a, kΔ=b for some 1≤j,k≤t}.

For p>B t+1, the two integers satisfy j=mh, k=nh by cross multiplication, hence every Δ∈K is an ordinary integer M/h in [1,M]. We will eventually force all successive start displacements x−z to lie in this rightward interval, i.e. all new starts decrease by 1 to M.

Whenever designated landings are isolated (none at distance ±g from another visited vertex), they cannot be parents in (1). Then the natural vertices, meaning V₀ and all later opposing landings, form t chains of step −a, rooted at V₀. Initially use singleton chains. A new z extends the chain whose end is z+a; this vertex must be a chain end since any existing successor would already be z. Equally there are t chains of step −b. This remains true if some isolated landing ceases to be isolated only because of an earlier visit far outside the range of present starts, as long as we check directly that it cannot be used as a parent.

Consequently, in a phase with only isolated designated landings, each current row x has at most t possible next starts z, determined before choosing the landing: take the unvisited common successors in (1) of natural vertices. Moreover, if t+1 consecutive displacements x−z are all equal to Δ, then Δ∈K. Indeed among the t+1 new starts two are successive extensions of one a-chain, so their distance is a and equals jΔ for some 1≤j≤t. The b-chains give kΔ=b likewise.

## 2. Parameters and the shifted palette

The following constants are deliberately generous. They bound the later deterministic phase. Put

    S=2tM,    J=t+S,      H₀=S(t+2S+2)+2,
    W=10B(H₀+2),           H₁=(2t+4)W,
    H=H₀+H₁+10.

We first play N preparation rounds, N a sufficiently large integer depending only on t. Take N>H, split into J stages of lengths n_j, each divisible by h=t+1, with n_j≥200 h² Σ_{i<j} n_i. Use fixed proportions and let N grow by taking a common multiple. The total number of rounds needed is ≤N+H. Define the natural range

    X = V₀ + [−10B(N+H), 10B(N+H)].

This contains all potential natural starts before any nonisolated intervention, since each comes from at most N+H steps of length a from a root. The extra room allows for the later barriers.

Take L=ΛN with Λ a fixed integer at least 10⁵(B+t+1), and U=X+[1,L]. Thus L≤|U|≤2tL. All these sets have size bounded in terms of t,N only. Choose θ so that these three color supports are pairwise disjoint:

    T₀ ∪ (X−X),      θ+U,      −θ−(U+X−X),

and the three vertex supports

    X,                θ+X+U,   −θ−[1,L]

are pairwise disjoint, also at mutual distances ±g. These constraints exclude only a bounded number of θ by affine equations with coefficients ±1 or ±2. We may enlarge the unshifted color support by {a,b}. Take p large enough throughout.

In preparation round i, at start x_i, choose E_i uniformly from U subject to its not previously having been chosen and x_i+E_i being distinct and at distance other than ±g from all earlier x_s+E_s. Play color θ+E_i, landing at θ+x_i+E_i. Fewer than 4N+1 choices are excluded. By induction all such moves are legal and isolated, and avoiding both targets requires the next start x_{i+1} to be natural and in X. Indeed a new start requiring the most recent designated landing as a parent would also require a visited neighbor at distance ±g, which does not exist. Earlier designated landings cannot have acquired such a neighbor because the natural range is separated. The opposing color is

    −θ−(E_i+Δ_i),     Δ_i=x_i−x_{i+1}.

So with sets Q={E_i}, P={E_i+Δ_i} accumulated to date, both sets grow without repetitions. At the start of each preparation round Δ_i can take at most t values, a set known before E_i is sampled.

## 3. Simultaneous suppression certificate

There is a preparation outcome with the following property for **every** x∈X and F⊆X of size ≤J such that x−q∉K for q∈F. There are ≥ηL integers w∈[1,L], for some η=η(t)>0, with

    w+q∈Q for all q∈F,      w+x∉P.                         (2)

This will authorize an actual move to −θ−w at start x; the enemy moves from there to F all have spent colors. The fact that only non-K offsets are requested is essential.

Here and below use the elementary bounded martingale difference bound: for n=Θ(N) sequential indicators, deviations of their sum from the sum of the conditional means by any fixed positive multiple of N have probability exp(−Ω(N)); this follows from Azuma–Hoeffding. All constants may depend on t and the fixed stage proportions. Polynomial union bounds over X,x,F, etc. are therefore harmless. The estimates are uniform in the fixed opposing strategy.

At the end of stage j we establish (2) for all |F|=j with η_j L candidates; η₀=1. At later stages any smaller F may be handled by extending it to size J at the end, choosing extra q with x−q∉K (there are enough since |X|≫J+t). Fix x,F and q∈F during stage j. For F∖{q} use the candidate set A of size ≥η_{j−1}L supplied before the stage. It is fixed conditional on that history. Let ρ=η_{j−1}. We are trying to add a payment E=w+q for w∈A while keeping x+w unpoisoned. Write Δ=x−q∉K.

Here are the estimates for this stage.

1. Except with exponentially small probability, fewer than |A|/8 candidates in A acquire a poison x+w∈P during the whole stage. At any one draw at most t|A| choices can cause this, so the conditional probability is ≤2t|A|/L. There are ≤N draws and L=ΛN.
2. Uniformly at every prospective start z∈X, fewer than |A|/8 candidate payments w+q can be ruled out by the collision of z+w+q with a designated landing coordinate x_i+E_i of this stage, allowing distance 0 or ±g. Indeed for fixed z, each draw hits the set z+q+A+{0,±g} with conditional probability ≤6|A|/L. Each such hit rules out at most three w. Use the same martingale bound and a union over z. These bounds apply at all intermediate times by monotonicity.
3. Start a tracked list containing up to D=⌈2η_j L⌉ already paid and unpoisoned members of A. Add new paid survivors as they appear, up to that cap, dropping any that become poisoned. Each draw has conditional probability ≤2tD/L of a loss from this tracked list, so except with exponentially small probability the total losses are <D/8. We choose η_j sufficiently small below, in particular D≤|A|/8.

The collision estimates for landings of *earlier* stages require separate treatment. If n_old rounds preceded this stage, at most 24 n_old starting values z in the whole field have ≥|A|/8 collisions with these older landings: sum over z to count at most 3n_old |A| incidences. Divide this stage into disjoint bursts of h=t+1 consecutive rounds. Call a burst favorable at its start u if none of the h hypothetical starts u−lΔ, 0≤l<h, is such a bad z. Since burst starts are distinct, at most 24h n_old bursts are unfavorable; at least half are favorable by the stage lengths.

At any favorable burst, until there is a new paid survivor or the cap is reached, try the event that successive samples all choose a payment E=w+q with w∈A still unpaid and unpoisoned. If a sample produces no survivor, it must have Δ_i=Δ: this is exactly the equality E+Δ_i=w+x. Thus the hypothetical starts are the actual ones as long as this event continues without success. A run of h such failures is impossible by §1. While the tracked list has never reached its cap and bounds 1–2 have not failed so far, at least |A|/2 choices at each such step work for the sampling event: exclude at most |A|/8 each for poison, already paid survivors, earlier collisions and current-stage collisions. A paid but poisoned member is already covered by poison. The conditional sampling probability is ≥ρ/(4t).

Formally mark a favorable burst a success if it gives a new paid survivor on some draw, or the cap has been reached or bounds 1–2 have failed by that burst's end. Conditional on the start its success probability is ≥α=(ρ/(4t))^h. This formulation uses no conditioning on future good events. A burst martingale, counting only predictably favorable starts, gives at least α n_j/(4h) such successes except with exponentially small probability. Choose, for example,

    η_j = min(ρ/64, α n_j/(100 h L)).

If the cap never occurred and all bounds hold, that many additions less <D/8 losses exceeds D, a contradiction. After any cap attainment, losing <D/8 leaves ≥η_j L at the end. This proves the inductive claim, uniformly for the polynomial number of requests. Taking N large establishes (2) with η=η_J. Take N still larger so ηL exceeds 100H. Fix a successful preparation history.

## 4. Installing short barriers

At the end of preparation record the terminal anchors of the t a-chains and the t b-chains, at most 2t vertices. Group them by cyclic order: cut at every forward gap greater than W and use the resulting clusters (there is a cut for p large). Each cluster has span ≤2tW when unwrapped. Just below its least anchor c prescribe the M consecutive points

    c−(2B(H₀+2)+M), …, c−(2B(H₀+2)+1).

There are at most S prescribed points. All are in X; different strips are separated by more than g and each strip has diameter <M≤g. Their distance from all anchors exceeds B H₀+g. Already visited points need no intervention.

Install each missing point y as a designated landing. If the color y−x is unavailable at the present start x, play a generic skip to a new isolated position instead. Choose skips away from X, all earlier designated landings and all later center candidates −θ−[1,L], including distances ±g. Also require that the skip color and every possible opponent color from the skip leading into X be outside X−X. Only boundedly many labels are excluded. During installation, as long as at most H₀ rounds have been used, every new start is still a natural extension of both original chains. For an unvisited z, any previously visited natural parent z+a must be a current a-chain end, and similarly for z+b. The ends have moved by at most B H₀ from the recorded anchors. A newly installed parent could not be paired with one of these at distance g, nor with another installed point, nor with an isolated landing. Hence (1) indeed uses only natural parents. This argument also handles strips intersecting previously visited natural vertices: a nonterminal natural parent already has a visited successor and cannot feed a new start.

All starts stay in X. The only spent colors in X−X are from T₀ and the at most two per successful installation, since preparation colors and both colors at skips avoid this set. For each point y, at most t+2S distinct starts can therefore have y−x blocked while it is being attempted: skips add no relevant colors. So installation finishes in ≤S(t+2S+1)<H₀ rounds, validating the bounds. The resulting current position lies above the strip of its anchor cluster and within B H₀ of an anchor.

## 5. Driving into a barrier

From now on call the initial vertices, all opponent landings, and the freshly installed points natural, excluding skips and preparation landings. There are ≤J a-chains: give freshly installed vertices their own singleton chains. At a designated turn with both targets denied, let F be the unvisited z satisfying (1) with natural parents and x−z∉K. There are ≤J by the a-chain ends. Every such z is in X: the natural starts have taken at most N+H steps of size ≤B from the roots or from installed points whose distance from some anchor is at most 2B(H₀+2)+M. This fits in the chosen X.

Use (2) to land at y=−θ−w. The required color −θ−(x+w) was not spent before installation by the disjoint supports and (2). The at most 2H newly spent colors and at most H already used centers with their distance-g neighbors exclude <100H possibilities, so choose a fresh legal isolated landing. It cannot form a parent pair with any natural vertex or any previous isolated landing. Thus a next denial must use natural parents and extends a natural a-chain. The next start cannot be in F: the cost from y to q∈F is θ+w+q, already spent. Every surviving move therefore decreases the start position by an integer from 1 to M.

In the unwrapped interval above the current cluster's installed strip there is room for fewer than H₁ such decreases. No step can skip the strip of M consecutive visited points and none can land on it. Consequently the targets cannot both remain denied. This contradicts avoidance and proves the theorem.

The sole substantial scale loss is the very small positive density emerging from §3. No effective useful prime cutoff or claim that every single specified color can be forced from every bounded prefix is asserted.
