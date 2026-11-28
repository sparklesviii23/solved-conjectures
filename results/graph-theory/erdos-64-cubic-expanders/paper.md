---
title: "Power-of-Two Cycles in 3-Connected Cubic Expanders"
author: "Pomirleanu Vlad-Andrei"
date: "28 November 2026 · review draft"
documentclass: article
geometry: margin=1.03in
fontsize: 11pt
mainfont: "DejaVu Serif"
sansfont: "DejaVu Sans"
monofont: "DejaVu Sans Mono"
colorlinks: true
linkcolor: blue
urlcolor: blue
---

# Abstract

For each fixed positive expansion constant, we give an argument for the existence of a simple cycle of power-of-two length in every sufficiently large 3-connected cubic expander. The argument separates the case where short cycles are sparse from the case where they are abundant. In the latter case, a protected chain of independent path-length adjustments is closed by a nonbacktracking bridge tuned to the target scale. Small theta graphs supply residue corrections, and a separate protected switch resolves parity. The construction also gives a version that avoids a prescribed polylogarithmic set of vertices and therefore tolerates arbitrary subdivision on polylogarithmically many exceptional edges. This is the fixed-expansion case of Erdős Problem 64, not the full minimum-degree-three conjecture.

# Statement and scope

All graphs are finite and simple unless otherwise stated. Write $\partial_G S$ for the edges of $G$ with exactly one endpoint in $S$, and put
$$h(G)=\min_{0<|S|\le |V(G)|/2}\frac{|\partial_G S|}{|S|}.$$
A dyadic cycle is a simple cycle of length $2^k$ with $k\ge2$. A graph is cubic if every vertex has degree three.

**Theorem 1 (fixed expansion).** For every $h>0$, every sufficiently large 3-vertex-connected cubic graph $G$ with $h(G)\ge h$ contains a dyadic cycle. In particular the conclusion holds for each fixed positive adjacency gap $3-\lambda_2(G)\ge\varepsilon$.

**Theorem 2 (avoidance).** For fixed $h>0$ and $A\ge0$, every sufficiently large graph in Theorem 1 has a dyadic cycle missing any prescribed set of at most $(\log n)^A$ vertices. In particular, arbitrarily subdividing at most $(\log n)^A$ edges does not destroy the conclusion (with a possibly adjusted threshold).

For the spectral implication test $3I-A_G$ on the centered indicator of a shore to get $|\partial_G S|\ge \varepsilon |S|(1-|S|/n)$. Conversely, the usual Cheeger inequality supplies a positive adjacency gap from fixed edge expansion. Constants in the proof may depend on $h$ and, for avoidance, on $A$.

Liu and Montgomery [1] obtained the power-of-two conclusion for sufficiently large average degree using length-adjusting structures. At degree three, there is little spare routing capacity. The argument here keeps the whole support of every chosen adjustment protected, with an explicit active endpoint that remains in an expanding block through every extension. The long path need only close the cycle to within the total range of the adjustable chain. A separate arithmetic correction then gives the precise length.

**Verification boundary.** This is a mathematical review draft based on an internal proof audit. The Lean companion is separate and covers the arithmetic it explicitly states; the spectral estimates, routing, and main graph theorems are not asserted as Lean-verified. No novelty or publication priority is claimed here.

# Spectral input and sparse short cycles

We use the following directed-edge walk. For a $d$-regular graph, an arc $(u,v)$ moves uniformly among the arcs $(v,w)$ with $w\ne u$. Denote the matrix by $P$ and arc reversal by $J$. Its stationary law is uniform on the $dn$ arcs. For an adjacency eigenvector $\phi$ of eigenvalue $\lambda$, set $U(u,v)=\phi(u)$ and $V(u,v)=\phi(v)$. Then $PU=V$ and $PV=(\lambda V-U)/(d-1)$. Distinct adjacency eigencoordinates give orthogonal arc blocks, since the cross inner product between a tail function and a head function is an adjacency pairing. On the complement of those blocks both incoming and outgoing sums vanish, and $P=-J/(d-1)$. Thus one obtains exponential bounds from the two-dimensional blocks without choosing a potentially ill-conditioned eigenbasis: use triangular Schur form and bound the off-diagonal entry of the $t$-th power by a constant times $t\rho^{t-1}$. The eigenvalues $\lambda=d,-d$ correspond to the rank-one constant mode and, when present, the exact bipartite phase. All logarithms below are natural except when a base is explicitly indicated.

## Two-sided mixing and the sparse-cycle case

Assume a connected cubic graph whose nontrivial adjacency eigenvalues have absolute value at most 3−ε; exclude −3 for a bipartite graph. Put r=1−δ=max(1/√2, ((3−ε)+√max(0,(3−ε)²−8))/4) for 0<ε≤3. The floor 1/√2 is required for complex-conjugate Hashimoto roots. The directed-edge nonbacktracking kernel P satisfies

`|P^t(a,b)−π_t(a,b)| ≤ (1+3t)r^t.`

Indeed each nontrivial orthogonal Schur block of the contraction P is triangular with diagonal moduli ≤r and off-diagonal modulus ≤1, so its t-th power is bounded by r^t+t r^(t−1). Since r≥1/√2 this is below the displayed bound; the complementary reversal block is smaller. Here π_t includes the bipartite parity projection.

Choose the dyadic L∈[6 ln(n)/δ,12 ln(n)/δ) and T=ceil(2 ln(n)/δ). For large n, L≥3T−3, all t≥T transitions mix pointwise by o(1/n), and if both outside segments of a bridge have length <T then the middle gap has length ≥T. Conditioning on the two fixed end arcs changes a prefix law by a bounded factor whenever its remaining suffix has mixing length: the likelihood ratio is a long transition entry divided by the full bridge entry. Two short opposite-end prefixes admit the same comparison to independent unconditioned paths via their long middle transition. Reverse the arcs to express the backward prefix. Choose the two random hubs at distance at least R=floor(log₂(n)/3) and choose two distinct first and last ports. One can sample before imposing hub separation, and discard the o(1) near-hub event. For bipartite graphs choose the same part for the even L. If g=ceil(2 ln ln(n)/δ) and B consists of vertices on cycles shorter than g, the stationary half-path comparison gives a discarded probability O(L|B|/n), at most 1/4 for |B|≤c(ε)n/ln n with sufficiently small c.

There are three types of collisions to exclude:
* A self-return with lag s<g is excluded on avoiding B. If lag s≥g and one outside segment has length ≥T, dominate the corresponding prefix, then bound its return by O(1/n+s r^(s−1)). Summing the at most L slots per lag gives O(L²/n+L g r^g)=o(1).
* Otherwise the two positions lie near opposite hubs, their prefixes can be dominated jointly by independent unconditioned prefixes, and any intersection requires their lengths to sum to ≥R. One has length ≥R/2, so the point probability is O(1/n+R r^(R/2−1)) up to a constant depending on r. Summing O(L²) pairs gives o(1). The same computation treats opposite-half intersections of different bridges.
* For intersections near the same hub, first discard self-returns. Among same-half cross-collisions choose one minimizing the sum s of the two position indices, excluding the shared root. They must enter their meeting vertex through distinct edges: otherwise their common predecessor would be an earlier intersection, or it would be their shared root approached by the same first edge. Join the two prefixes by reversing the second. This is a nonbacktracking walk of length s from the first prescribed directed edge to the reverse of the second. In independent prefix laws, pairs with such a join have probability exactly 2P^(s−1)(a,reverse(b)); the factor 2 follows by comparing two fixed first edges (s−2 random steps) with one (s−1 steps). Bridge conditioning costs at most a constant. A collision with s<g forces a visit to B; the other collisions sum to O(L²/n+g²r^g) because there are ≤s slots per combined length.

Since r^g≤(ln n)^−2, all collision terms are o(1). With positive probability the two bridges are simple and internally disjoint and give the advertised dyadic length 2L∈[12 ln n/δ,24 ln n/δ). This establishes the sharper two-sided result, not merely the preceding looser order bound.

## One-sided mixing and near-bipartite graphs

**Lemma (sparse short cycles).** Fix d≥3 and γ>0. Suppose H is connected, simple, d-regular, and λ₂(A)≤d(1−γ), with no hypothesis on λ_min. For suitable constants A₀,C,c>0 and sufficiently large n, if at most c n/ln n vertices lie on cycles shorter than ceil(A₀ ln ln n), then H contains a dyadic simple cycle of length at most C ln n. Only two bridges, with distinct ports at each end, are needed here.

It is insufficient to say even powers mix uniformly inside an approximate bipartition. A single negative mode must be separated and controlled pointwise.

### At most one near-negative adjacency mode

Let κ₀>0 be a sufficiently small fixed multiple of γ/(d+1), also small enough for the root estimates below. For any ℓ²-unit real x with xᵀAx≤−d(1−κ₀),

`sum_{uv∈E} (|x_u|−|x_v|)² ≤ sum_{uv∈E}(x_u+x_v)² ≤ d κ₀.`

The positive spectral gap gives variance of |x| around its mean at most κ₀/γ. Hence || |x|−n^(−1/2)1 ||₂² ≤2κ₀/γ. At most 200κ₀ n/γ vertices have absolute coordinate outside [0.9,1.1]/√n. If the near-negative subspace contained two orthonormal vectors x,y, the same estimate would apply to their normalized sum z. At a simultaneous typical vertex, |z| is either at least 1.8/√(2n) or at most 0.2/√(2n), both impossible. Such a vertex exists for κ₀ small, a contradiction. Thus there is at most one near-negative eigenvalue. The exactly bipartite case is already handled by parity; assume below −d<λ=−d(1−κ)<−d(1−κ₀) with 0<κ<κ₀. If no such eigenvalue exists the previous two-sided argument applies.

Let φ be its ℓ²-unit eigenvector. Each sign has a positive linear-size population, since sum φ=0 and || |φ|−1/√n ||₂²≤2κ/γ. Discard all atypical vertices and their neighbors. Also discard endpoints of edges with equal signs at two typical vertices: their count is O_d(κn), since each such edge contributes at least 3/n to sum(φ_u+φ_v)²=dκ. For small κ₀ both signs still have linearly many remaining good vertices, and each arc incident to a good vertex joins opposite signs and typical magnitudes.

### Separate the negative directed-edge mode

Put q=d−1. For λ near −d the larger-modulus NB root is z=−s with s close to 1, satisfying λ=qz+1/z. The other root has modulus 1/(qs) bounded away from 1. Define U(x,y)=φ(x), V(x,y)=φ(y), J as reversal, a=1/(qz), and F=V−aU. Then PF=zF and P*JF=zJF, since P*=JPJ. The rank-one projector has entry

`K(e,f)=F(e)·(JF)(f)/D,   D=<F,JF>=λ(1+a²)−2ad.`

Here D approaches −d(1−1/q)² as λ→−d, hence is negative and bounded away from zero. Both eigenvectors have bounded ℓ² norm, so K and the other root's projector on their block are uniformly bounded even at λ→−d. All other arc blocks mix exponentially by the fixed remaining two-sided gap, giving

`P^t(e,f)=1/(dn)+z^t K(e,f)+O(C₀ρ^t).`

This follows from the directed-edge decomposition, with no uniform coordinate-basis conditioning assumed on the exceptional block.

For the needed entry bounds, let S=(I+A/d)/2 be the lazy vertex walk. It has nontrivial eigenvalues in [0,1−γ/2], so S^t₀(x,y)≤2/n for t₀=ceil(2 ln n/γ). Also S|φ|≥(1−κ/2)|φ| coordinatewise, by adjacency nonnegativity and the eigenvalue equation. Thus

`||φ||∞ ≤ (2/√n) exp(κ t₀).`

The projector entries are O(n^(−1) exp(2κt₀)), hence O(n^(−1/2)) uniformly in all matrices in this family for small κ₀. For long times t≥2t₀, their weighted contribution is O(1/n), because

`dκ=(1−s)(q−1/s),   s≤1−κ,   s^t≤exp(−κt).`

Therefore **every** long entry is O(1/n); for all times the general upper bound is O(n^(−1/2)+ρ^t).

### Choose bridge endpoints so the slow term is helpful

Choose the two hubs uniformly within good sign classes so their signs agree for even L and disagree for odd L. For edges a₀ out of the first hub and b₀ into the last hub, F(a₀) has the sign of the head of a₀, and (JF)(b₀) the sign of the tail of b₀: good incidences have opposite typical signs and |a|<0.9/1.1 for small κ₀. Their product has the sign of the product of hub signs. Since D<0 and z is negative, z^(L−1)K(a₀,b₀) is nonnegative with the chosen hub signs. For sufficiently large L=Θ(ln n) this gives P^(L−1)(a₀,b₀)≥1/(2dn). There is no lower bound needed for other entries.

Apply the two-sided collision enumeration with the new pointwise bounds: a sufficiently long segment has uniform upper bound C/n and the full bridge denominator is ≥1/(2dn), so both prefix density comparisons remain bounded. Unconditioned edge-start biases sampled from good hubs are bounded densities with respect to uniform directed-edge stationarity, and the chance of hitting the discarded short-cycle set remains O(L|B|/n). Hub separation is again typical. Pointwise estimates for positions a distance t from their anchor now use O(n^(−1/2)+ρ^t), still summable over O(log² n) position pairs for cutoff R=ceil(A₀ ln ln n) with A₀ large. All local collision and closed-loop reasons are unchanged. Take a dyadic L beyond three mixing lengths, with constants increased as needed, and choose the compatible good signs. This completes the sparse-short-cycle part of the proof.

# Tuning the length of the closing path

The first estimates below are presented for a two-sided gap. The final subsection of the construction treats the additional near-negative mode.

## Deterministic distance sandwich

Let W(0),…,W(L) be a walk, and let its trace be the graph consisting only of its visited edges. Suppose repeated vertices occur only at index separations <g, with g≥2. Split at times t_j with each block length ≥4g+2. Let X_j be the distance between that block's endpoints in its own edge trace. Then

`Σ_j X_j − 4g·(#blocks) ≤ d_trace(W(0),W(L)) ≤ Σ_j X_j.`

The upper estimate follows by concatenating the block shortest paths. For the lower estimate let S_j be the set of walk vertices in times within g of an internal boundary t_j; use a one-sided window of length g at both outer endpoints. Distinct windows do not share vertices by the no-long-repeat condition. Removing S_j separates all vertices before its window from all vertices after it, since outside vertices cannot have occurrences on both sides and each trace edge comes from consecutive indices. On a trace-shortest path, for each consecutive pair of windows take the portion between the last hit of the first window before the first hit of the next. These portions are disjoint and their interior vertices have all occurrences strictly between the two windows (crossing outside would require an extra window hit). With block length >4g+1 no single edge can directly join the two windows. Every edge of a chosen portion is therefore in the block trace, including its edges incident to the windows, since their other endpoints have all occurrences in the block. The starting/ending window hits have an occurrence in the block at distance at most 2g from its corresponding time boundary, thanks to the diameter bound on each vertex's occurrence set. Adding those two trace connectors turns the portion into a walk in the block trace between its endpoints. Hence its length is ≥X_j−4g, and sum gives the claim. The same argument includes a leftover last block if its length is ≥4g+2; a shorter leftover can be merged into the previous block.

## Long repeated vertices

Use the directed-edge exponential mixing bound of the preceding section for a fixed spectral-gap cubic family. This calculation uses no sparse-short-cycle property. Take L=O((ln n)^4), and g=ceil(C_g ln ln n) with C_g a sufficiently large fixed constant . For an unconditioned stationary walk, a particular lag s≥g returns to its previous vertex with probability O(1/n+(1+s)r^(s−1)); summing by lag gives O(L²/n+L g r^g)=o(1). The same applies to a fixed-edge conditioned bridge for pairs having an outer prefix or suffix of length at least a mixing time T=O(ln n), by the bounded-density one-edge comparison. For the pairs near opposite bridge ends, dominate the two end prefixes jointly by independent NB prefixes via the long middle transition. If the two anchors are separated by R and R is a sufficiently large multiple of ln ln n, an intersection requires that at least one prefix length be ≥R/2. The pointwise entry bound then gives o(1) after summing O(L²) position pairs. Thus the deterministic sandwich applies with probability 1−o(1), uniformly for the bridge end data below. Anchor separation is an actual assumption, not a consequence of just being far from the chain.

## Linear speed and tuning

Let b₀ be a sufficiently large even constant multiple of ln n. For a stationary directed-edge walk segment of b₀ steps, its end is close to uniform conditional on the initial arc (within the appropriate parity class), so its graph distance from the start is at least c ln n except with probability O(n^−c') by a cubic ball-volume bound, say for radius floor(log₂(n)/3). This supplies a linear speed lower bound when applied to **small blocks of size b₀**, not directly to a block B≫ln n. For a stationary block of B≫b₀ steps and B=O((ln n)^4), partition it into b₀-sized pieces, merging the last short piece. With probability 1−o(1) all piece graph distances exceed c ln n and there are no long self-repeats. Apply the deterministic sandwich within this B-block. The total loss O(g B/b₀) is o(B), so the stationary mean μ_B of its trace distance satisfies μ_B∈[c''B,B]. These estimates are uniform in the start parity class, if the quotient is bipartite.

For the conditioned bridge choose length L=mB+2T+O(1), so m consecutive interior blocks of even length B are separated from both bridge ends by at least T steps. The law of the entire interior segment is dominated by a fixed constant times the stationary phase-compatible walk on the same segment: the conditional likelihood ratio is a product of two long transition probabilities divided by the full bridge transition and by the stationary initial arc probability. All ratios are bounded by pointwise mixing. In particular one need not assert concentration of all conditioned blocks by a theorem on dependent unconditioned samples.

For the stationary interior segment, the block rewards X_j have range [0,B]. Adjacent blocks may be dependent, but blocks separated by k≥2 have covariance O(B²·||(P restricted to nontrivial modes)^((k−1)B)||), by conditioning each reward on its intervening boundary state. In the bipartite case even B makes all block start states have the same parity; the stationary phase measure therefore removes the period mode. The variance of the sum is O(m B²), and the mean is m μ_B. Chebyshev transfers by bounded density, giving fixed arbitrarily high success probability for error O(√m B). Sandwich and the two trimmed tails give a trace path length within

`O( T + m g + sqrt(m) B )`

of m μ_B with that probability. This is an existence argument; a slowly growing multiple yields 1−o(1) if desired.

Given a desired positive closing length A_* between constant multiples of (ln n)^3 and (ln n)^4, take B even of order A_*^(1/3)g^(2/3); then B≫ln n. Choose m nearest to A_*/μ_B, which tunes the center to within O(B), not necessarily O(ln n). Because mB=Θ(A_*), the total tolerance including rounding is

`O(ln n + A_*^(2/3)g^(1/3)),`

which is o((ln n)^3). The speed lower bound and length tuning follow without asserting any limit speed or equidistribution modulo an integer for the loop-erased bridge.

## Protection

Assume the adjuster chain joins u,v and all its adjustable versions lie in a protected set F of O((ln n)^4) vertices. Suppose there are vertex-disjoint escape rays from u,v to anchors a,b, avoiding F except at u,v. Assume their lengths are O(ln ln n), the anchors are farther than R=ceil(C_R ln ln n) from F and from the opposite escape ray, and dist(a,b)≥R. Fix compatible first and last arcs for the bridge (choose the length parity compatible with a,b in a bipartite expander). For any forbidden vertex set V of this size, a bridge marginal near index t is dominated by twice its unconditioned prefix law from the closer anchor. Summing arc entries via Cauchy–Schwarz gives a V-hit probability O(|V|/n+√|V|·(1+t)r^(t−1)) at positive prefix length t. For F before R steps hits are impossible by distance; beyond R the sum is o(1) for large fixed C_R. Thus the entire bridge avoids **all** switches of the chain. For each escape ray, the bridge can hit it only within T steps of its own end with probability 1−o(1): near the other end distance rules out hits below R, and the same bound beyond R makes all remaining hits negligible (including wrong-end hits). Retaining allowed hits near the correct end changes the u-v trace-plus-rays distance by at most O(T+g): concatenate for an upper bound, and for a lower bound join the intermediate trace segment of a shortest u-v path to a,b by the ≤T end prefixes/suffixes. Such segment exists between the last exit of the first ray and first entry into the second, since the rays are disjoint. Its ends necessarily occur within the respective T-step windows.


# Protected-chain construction and proof of Theorem 1

## 1. Robust large expander block after deletion

Let the maximum degree be at most three and the starting graph be 2-connected with edge-expansion h>0. Delete a set D of polylogarithmic size. Repeatedly remove a set of size at most half the current order whose current edge boundary has size <(h/2) times its size. The total removed U has size O_h(|D|). For any prefix of removals, its original boundary outside D is bounded by the sum of the deleted boundaries, ≤(h/2)|U|; its edges to D number ≤3|D|. Until |U|≤n/2 this gives |U|≤6|D|/h. It cannot first jump beyond n/2 for large n: the previous total is O(|D|) and the single step is at most half the remaining graph, so the new total is n/2+O(|D|) and original expansion applied to the smaller side would contradict the same boundary upper bound. The surviving graph has order n−O_h(|D|) and expansion h/2.

In the block-cut tree of this survivor, put vertex weight at the unique block for each nonarticulation, and at its articulation node otherwise. Take a weighted centroid. If it is an articulation, its at most three branches of weight at most half survivor order each have boundary ≤3 and hence weight O_h(1), contradicting large order. Thus it is a block; all its hanging components off an attachment vertex have order O_h(1) by the same bound. Each must have an edge to D∪U in the starting 2-connected graph, or that attachment would separate it originally. There are O(|D|+|U|) such components. Consequently the centroid block has order n−O_h(|D|); in particular it is not an edge block. It inherits expansion h/2 by adding to a shore all hanging components attached to its vertices. Both augmented shores are at least as large as their respective shores of the block. Diameter is O_h(log n) by ball growth.

In all iterative chain steps apply this to the **original** G with a cumulative deletion set, so its guaranteed expander block keeps the same fixed expansion. When applied to a smaller certified block in a local operation the threshold can halve again, but that auxiliary block is not the next invariant.

## 2. The asymmetric protected-extension invariant and its repair

Let F include the whole selected chain and every vertex of each switch gadget, with active endpoint w. Let two permanent guards be frozen. Keep any specified induced 2-connected block B of expansion ≥c, where c=h/4, complement O(polylog n), disjoint from guards and from F except w. It need not equal a canonical newly computed block.

A candidate switch support W of size O(log n) is chosen inside B at distance more than 6/c+2 from G−B, and entirely outside a ball around w in B of size larger than the O_h(|W|) defect of peeling B−W. Such ball has radius O_h(log log n) with polylogarithmic volume. The insulated condition applies to the whole support, not just a single vertex. Let B_out be the large 2-connected expander block of B−W from construction subsection 1. Any set X of at most two vertices separating W from B_out inside B would trap the components meeting W−X in the small complement of B_out. The union has B-boundary at most six, hence size ≤6/c. Each component meets W so it cannot touch G−B. This would be a 2-vertex cut in G. Hence three vertex-disjoint routes from W to B_out exist; truncate at last W and first B_out, giving length O_h(|W|) because all intermediate vertices lie outside B_out. (For a ring, the starts are distinct actual ports.) Choose any two supported inlet/outlet vertices x,y whose local routes we wish to use. Their order can be reversed without changing lengths.

In B delete W except x,y. A path from w to one of x,y of length O_h(log n) exists: w can reach B_out along its W-free ball, and then use the small diameter of B_out and a fan route. Use a shortest such path P. Peel B_out−V(P) to a large expanding subgraph H**, disjoint from P. In the unit-vertex-capacity network from {x,y} to two unit sinks w and a collection sink for H**, no one-vertex cut is possible: of the two fan paths at least one survives a single deletion, B_out minus the deleted vertex is connected and meets H**. Deleting the collection sink still leaves P, and deleting w still leaves the fan-to-H** route. A residual augmentation of P can be truncated at its first H** vertex, using its unused capacity there. All preceding visited split vertices lie in the O_h(log n) complement of H** inside B. Thus the resulting pair of disjoint routes to w and z∈H** has total length O_h(log n); its only vertex in H** is z. Attach the chosen gadget x–y route between them. The whole switch support and connecting routes are added to F, leaving H** otherwise untouched.

Now compute the large block B' afresh from G after deleting the two guards and this new F except z. Its complement is polylogarithmic. In H** a radius O_h(log log n) ball from z meets B'. Append a shortest first-hit path to B' in H** and move the active end to its first B' vertex. **Keep B' itself** as the next certified block: the hop touched no other vertex of B'. It is not valid to assert automatically that a second fresh peel after the hop still selects that endpoint; the invariant avoids this assertion. This proves a genuinely repeatable deterministic routing step.

## 3. Fix both ends with two reserves chosen before routing

Choose two disjoint metric balls T_L,T_R at centers separated by Ω(log n), both of order Θ((log n)^K) for a sufficiently large fixed K. Use the first radius reaching the prescribed volume; degree bounds give bounded overshoot and a lower bound on radius, and expansion gives upper radius O(log log n). In particular both radii exceed the constant-times-log-log protection needed for the closing walk. The centers can be chosen far apart by the cubic ball-volume upper bound. Freeze both balls throughout the routing, and compute the first large block B outside them. Their sizes are comparable, so expanding a constant number of layers from T_L in G reaches B: its complement is O_h(|T_L|+|T_R|). The shortest first-hit connector starts at a boundary vertex of T_L and does not meet T_R (far away). Start the chain with it. Its arrival vertex is active; retain B unchanged.

At the end F has O_h((log n)^4) vertices, much smaller than each reserve. In G−(F−{w}) a constant number of layers from T_R reaches the last B, since until then it avoids the distant T_L and edge expansion from a set of size at least |T_R| loses only O(|F|) boundary edges. A shortest first-hit route from T_R to B starts on the boundary, avoids all protected vertices except possibly w, and has O_h(1) length. Connect its B end to w inside B using logarithmic diameter. This is simple because the first-hit route has no other B vertex. The final chain endpoints are on the two frozen-ball boundaries and all its switches lie outside both interiors. After routing, the two shortest rays from these endpoints to the ball centers are disjoint and O_h(log log n), and each anchor is far from the full protected chain and from the opposite ray. These are precisely the protected closing hypotheses above. This construction does not require the left endpoint to survive any peel and does not assume the theorem's endpoint claim before proving it.

## 4. Produce +2 residue blocks in the active core

An insulated theta with an actual edge uv as one arm can always be found. First remove from B the neighborhood of G−B of fixed radius >6/c+2 and the polylogarithmic active-end exclusion ball; peel and take its giant 2-connected block B_safe. It has order n−polylog and fixed expansion. Pick an edge uv far (a sufficiently large fixed radius) from G−B_safe. Form the giant block of B_safe−{u,v}; its complement within B_safe has O_h(1) vertices. If deleting one additional vertex z separated u,v in B_safe−uv, then one side would lie outside that giant block (which remains connected after z), have O_h(1) vertices and be far from G−B_safe. Relabel u,v if necessary so the small component contains u. This component is nontrivial (u retains a neighbor other than v,z by insulation and degree three), and would be separated in G by {v,z}. Contradiction. Thus B_safe−uv has two internally disjoint u–v paths. It is connected and retains a fixed edge-expansion constant after deleting one edge: use h′|S|−1 for large cuts and integrality of a nonempty cut for smaller ones. Start a shortest u–v path, delete it from B_safe−uv and peel to a giant unused expander. Shorten a residual augmenting path between its first and last visits to this unused expander along a path of logarithmic diameter; no other residual vertices there need be retained. The pieces outside have total O(log n) vertices. This yields an insulated theta J with arms 1,b,c and total size O(log n). In the unpeeled active block B both J and the cycle C_c consisting of arm c plus uv obtain their three fan ports by construction subsection 2. They are insulated from G−B and avoid the active-end ball by construction.

**Split-port type.** If the three chosen ports lie on both long arms, choose x on arm b and y on arm c, giving splits (b1,b2),(c1,c2) relative to u,v. Four local path lengths are

`b1+c1, b2+c2, b1+1+c2, b2+1+c1.`

A first copy can supply shift 1+c2−c1, and a second with the same c2−c1 residue modulo D can supply shift 1−(c2−c1). Toggle them jointly to get +2 modulo D. Their real shifts may have either sign and total magnitude O(log n).

**Same-arm type.** If all theta ports lie on arm b, on the outer pair of those ports one may replace arm c by the edge uv (shift 1−c). On the cycle C_c, three fan ports have consecutive arc gaps d1,d2,d3. Their complementary-arc shifts Δ_j=c+1−2d_j sum to c+1. Match four thetas of the same ordered residue signature (Δ1,Δ2,Δ3) modulo D. Route positions 1–3 as the three cycle shifts (one per copy) and position 4 as the bypass shift 1−c. Their sum is +2 modulo D since c+1 is fixed modulo D by the signature. The switch is again independent from other blocks with absolute shift O(log n). No need to use four routes in a single support.

Route the thetas **online** with construction subsection 2, assigning alternating roles within each of D split buckets and cyclic roles within each of D³ same-arm buckets. After 3D³+5D placements there are at least D−1 completed blocks: leftovers ≤D+3D³, and fewer than D−1 completed blocks could account for at most 4(D−2) additional placed gadgets. Freeze leftovers. At most D−1 necessary blocks are used, so their total real shift budget is O(D log n), not O(D³ log n). Entire routed overhead is still polylog and below the bulk length scale.

## 5. Assemble the bulk, close at a tunable dyadic target, handle parity

Choose the short-cycle cutoff to be the maximum of the sparse-case cutoff and the cutoff used in the one-sided closing estimate. In the sparse-short-cycle case use the sparse-cycle argument. Otherwise a dominant shortest-through-vertex ring length ℓ≤g=O(log log n) covers n/polylog vertices, hence has a disjoint packing of n/polylog rings. Each shortest-through-vertex ring is induced. Insulation excludes only polylog candidates at each stage: the removed block complement has polylog size, buffers and active-end balls have polylog volume, and ring supports are disjoint. Route t=ceil((log n)^3) of them using construction subsection 2. From the three signed ring shifts choose a positive one at least ℓ/3 (their sum is ℓ). Pigeonhole gives a positive common D≤ℓ on at least t/ℓ selected rings, so retaining just these switches gives progression width at least t/3. In particular the bulk overhead need not include an extra log log factor. Freeze all other bulk switches. If D=1 no residue gadgets are needed. For D>1 attach the +2 blocks of construction subsection 4. If D is even their residues cover the whole even subgroup; if D is odd they cover all residues. All physical main-chain lengths are O((log n)^4).

Let a be the base chain length (bulk shortest on its retained switches), W its progression width, and R the absolute budget of residual shifts including the optional odd switch. Choose dyadic M≥2(a+W+R) minimal and tune the closing length to A_*=M−a−W/2. This lies between constant multiples of (log n)^3 and (log n)^4. The trace argument, with the one-sided correction below, supplies a simple protected closing path within o(W) of A_*; its chosen parity is specified below. Any necessary residue block causes a total shift of absolute value ≤R=o(W), so once a desired residue is set the remaining difference is a multiple of D lying strictly inside the bulk interval. This reaches exactly M.

If G is bipartite the assembled cycle is automatically even. If G is not bipartite, construction subsection 6 installs a protected odd switch, so the base cycle can be made even after choosing the closing path. This suffices for any even D; for odd D the +2 blocks cover all residues regardless.

## 6. Select the two reserves so a rare odd cycle stays in the active core

The large left/right reserves in construction subsection 3 are necessary for clean closing geometry, but need not be chosen arbitrarily. A positive size penalty in the cut minimization gives a way to choose them without sacrificing a specified odd cycle.

**Guard-selection lemma.** Let G be the original 3-connected cubic graph with edge expansion h. Given any prescribed polylogarithmic set Z, and fixed reserve volume (log n)^K, one can select a pair of disjoint metric balls of that volume up to constant overshoot, whose centers are separated by Ω(log n), whose centers are also far from Z whenever Z has polylog order, and such that G minus the two balls contains a certified induced 2-connected block B of edge expansion at least h/4, with polylogarithmic complement, containing Z. In the nearly bipartite case the centers may also be required to lie in the good-hub set of the spectral argument: it has a positive linear fraction, and there is no requirement here that their signs be prescribed separately.

Proof. Take n^a pairwise disjoint guard sets D_j, each a union of two such balls, for a small fixed a>0. This is possible by elementary greedy packing: all radii are O(log log n), the fraction satisfying any good-hub condition is positive, and for each pair one asymptotically smaller Ω(log n)-separation exclusion ball suffices. Exclude all prospective centers within a small fixed multiple of log n of the vertices of Z; their total forbidden volume is o(n). Each D_j has O((log n)^K) vertices.

For each j choose X_j minimizing

`f(X)=|∂_G X|+α|X|,  α=h/4,`

over D_j⊆X and |X|≤n/2. Comparison with X=D_j and expansion give |X_j|≤(3+α)|D_j|/(h+α), so these sets are all polylogarithmic. The induced remaining H_j has edge expansion at least h/4. Indeed for S disjoint from X_j, |S|≤half the order of H_j, if |X_j∪S|≤n/2, minimality yields

`|∂_(G−X_j) S| ≥ E(S,X_j)−α|S|.`

As |∂_G S|=|∂_(G−X_j) S|+E(S,X_j)≥h|S|, this gives inside boundary ≥(h−α)|S|/2. If the union constraint fails, |S| is within |X_j| of n/2, so the simpler comparison |∂_(G−X_j) S|≥h|S|−3|X_j|≥(h/2)|S| works for large n. In fact the displayed estimates give at least 3h/8.

If X_i does not meet D_j and X_j does not meet D_i, the competitors X_i\X_j and X_j\X_i are feasible for their respective minimizations. The edge-cut function is posimodular: δ(X_i)+δ(X_j)≥δ(X_i\X_j)+δ(X_j\X_i). The two size penalties differ by 2α|X_i∩X_j|, so the two minimizer inequalities force X_i∩X_j=∅. Direct an auxiliary conflict edge i→j if X_i meets D_j. Since the guard sets are disjoint, each outdegree is polylogarithmic; the underlying undirected graph has polylogarithmic average degree. A greedy/random-order independent-set bound supplies n^a/polylog mutually nonconflicting choices, hence pairwise disjoint X_j's. Pick one not meeting a constant-radius neighborhood of Z, which only rules out polylog many pairwise disjoint X_j.

Finally take the largest block of H_j as in construction subsection 1 (no additional peel), a 2-connected induced expander B with all off-block components of bounded order, each adjacent to X_j. Those components are within bounded graph distance of X_j. Increase the earlier excluded neighborhood radius by that uniform bound. Then B contains Z, has expansion at least 3h/8, and has polylog complement. This proves the lemma.

If G is nonbipartite, choose a shortest odd cycle C_odd before selecting guards. It is induced and has length O_h(log n), by a BFS tree and the expander diameter bound. Choose Z equal to a sufficiently large fixed-radius neighborhood of C_odd, as needed for insulation in construction subsection 2. Choose the two reserves by the guard-selection lemma, and start with the short left connector into its certified B. Since the left guard is far from C_odd, the incoming active-end ball misses that cycle. Apply construction subsection 2 to C_odd as the very first switch gadget. Its two arcs between any usable inlet/outlet differ by an odd integer of absolute value O_h(log n). Continue the bulk and residue routing, keeping this switch protected. In the bipartite case simply omit this extra gadget and no special guard selection is needed (though the lemma is available).

For the dense-short-cycle case this makes even parity attainable independently of the closing walk and the bulk progression: choose the odd switch if necessary, and then the even +2 residues and the bulk progression reach the exact dyadic target. It does not matter that a near-negative spectral mode allows a controlled denominator only for the sign-compatible bridge parity; use precisely that bridge parity. For sparse short cycles use the one-sided sparse-cycle argument directly. Thus the absolute negative-gap restriction in construction subsection 5 is unnecessary and the positive-gap theorem is proved. The theorem remains asymptotic and 3-connected cubic; arbitrary low-expansion cubic graphs and the original minimum-degree-three conjecture are not conclusions.


## 7. One-sided gap in the tunable closing bridge

Use the deterministic sandwich, speed, tuning and ray geometry above, with the following spectral replacement. The one-sided spectral analysis supplies uniform bounds O(n^(-1/2)+ρ^t) for every transition entry, O(1/n) on times ≥T=Θ(log n), and a full bridge denominator Ω(1/n) for good centers with sign-compatible length parity. In the two-sided case no parity constraint is needed unless the graph is bipartite. In the latter case use the exact phase projection. Both start and end edge choices can be fixed. The entire central walk segment trimmed by T steps on both sides is dominated in law by a fixed constant times the stationary walk on that segment (phase-conditioned in the exactly bipartite case): multiply the two long outside transition probabilities and divide by the full bridge transition and the stationary probability of the initial central directed edge. Likewise each half is dominated by the appropriate unconditioned prefix law, and two end prefixes with a ≥T-step gap are jointly dominated by a constant times the product of unconditioned laws.

For L=O(log^4 n), short pointwise bounds summed over forbidden sets of size O(log^4 n) give o(1) total hitting probability at times beyond R=C_R log log n from the corresponding end, for sufficiently large C_R. Before R steps the distance protection excludes all hits to the full switch support F and to the opposite ray. Visits to an own ray are confined to its own initial or terminal R-step window. The no-long-repeat estimates in the two-sided trace argument become O(L² n^(-1/2)+Lρ^g) for lag ≥g when one outer segment is long, and O(L² n^(-1/2)+L²ρ^(R/2−2)) for opposite-prefix pairs: conditional on either prefix vertex, the other one's point probability is small whenever its length is ≥R/2−1, as separation forces for a collision. These are o(1) with fixed large C_R and g=C_g log log n. These estimates also show the no-long-repeat property for individual stationary blocks. The linear-speed proof uses only the O(1/n) upper bound for O(log n)-step transitions, not a uniform approximation from below, so it still gives c_0 B≤μ_B≤B for any block length B of the chosen order.

There is one essential correction to the block variance. If a nonbipartite graph has the exceptional negative mode of the one-sided spectral analysis, take the central block length **odd**, still of order A_*^(1/3)g^(2/3). For stationary blocks the covariance of rewards at lag k≥2 is

`a_B z^((k−1)B) + O(B² ρ^((k−1)B)),`

where P^t=Π+z^t K+O_op(ρ^t), z∈(−1,0), and a_B is the fixed pairing of the centered conditional rewards on either side of K. The conditional vectors each have L² norm ≤B in the uniform directed-edge law, so |a_B|=O(B²) by the bounded projector norm. The amplitude is the same for all k because the block rewards are stationary translates. As z^B is negative, the sequence (m−k)|z|^((k−1)B) decreases for k≥2, and its alternating signed sum is bounded in magnitude by its first term, at most m. Thus the exceptional part contributes O(mB²) to the variance even if z approaches −1 arbitrarily fast. All fast-mode covariances and the adjacent-block terms also contribute O(mB²). In the exactly bipartite case use even blocks and the phase-stationary variance bound of the two-sided trace argument; in the remaining two-sided case there is no exceptional term.

Choose m nearest to A_*/μ_B. The trimmed tails have length T+O(1), so the required full length parity can be set by adding one step to a tail without changing the stationary mean of the central sum (keep its initial phase fixed in the bipartite case). Chebyshev with a sufficiently large fixed tolerance, the bounded central-segment likelihood ratio, and the simultaneous o(1) failure bounds above give a positive-probability bridge with central sum within O(sqrt(m) B) of m μ_B. The deterministic sandwich bounds the full trace distance within O(T+mg+sqrt(m) B+B) of A_*. Adding the two rays perturbs the trace distance by O(R+log log n): the trace-only portion between the last exit of the first ray and first entrance to the second has bridge endpoints in their respective R-step windows, and connecting there to the two anchors costs at most 2R. The upper bound is immediate by concatenation. Hence the simple shortest closing path in the trace plus rays avoids F except the two chain endpoints and has length A_*+O(log n+A_*^(2/3)g^(1/3)), which is o(W). The parity toggle in construction subsection 6 is independent of these events. This supplies the one-sided closure used in construction subsection 5.

# Proof of Theorem 2

Write H for the original cubic expander and Z for the prescribed forbidden vertices. All constants may now also depend on the exponent A.

In the sparse-short-cycle case above, sample both bridge hubs as in its appropriate one-sided regime. The same stationary-start domination and two-half bridge comparison used there to avoid short-cycle vertices give O((log n)|Z|/n) additional probability of hitting Z, including the endpoints. This is o(1), so the exact dyadic bridges still avoid Z.

In the dense-short-cycle case peel H−Z as in the peeling lemma to get the large certified 2-connected expander block B0, and set Z0=V(H)−V(B0), still polylogarithmic. Every path to be used below, including the closing path, will avoid Z0. Choose both guard balls with centers a small fixed multiple of log n away from Z0 and each other. The required good center fraction for H's rare negative mode is still available after this exclusion. At their O(log log n) radii the balls computed in H and B0 agree. Take guard volume (log n)^K with K chosen larger than the exponent of |Z0| and the chain-size exponent. During routing every fresh peel is computed from H with Z0, guards and the cumulative chain deleted, so the next certified block is inside B0 and its complement in H is polylogarithmic. Use a common fixed lower expansion constant c≤h/8. All regular gadget min-cut claims still use H's original 3-connectivity, since we choose their supports deeply insulated from the active block complement in H. Only polylogarithmically many of the n/polylog packed rings are excluded, as in the protected-chain proof, and residue theta construction is unchanged. The initial/final first-hit connector searches take place in B0, using its expansion and block defect O(guard volume).

Parity has two cases. If B0 is bipartite there is no parity switch to install, even if H itself is not bipartite. If B0 is not bipartite, choose a shortest odd cycle in it of length O(log n) by its expansion/diameter bound. Apply the reserve-selection lemma **inside B0**, reserving a certified block containing that odd cycle, with guard centers also far from Z0 and the cycle. The minimizer argument needs only the 2-connectivity and expansion of B0 (the former ensures hanging components must touch the deleted set). For this *one* initial gadget we need only two disjoint fan paths to its auxiliary exterior block, not three: in the initial retained block B, both the cycle and the auxiliary exterior B_out have at least two vertices, and 2-connectivity of B rules out a one-vertex separator between these sets. Menger gives two disjoint paths, truncated from their last hit of the cycle to their first hit of B_out; their lengths are O(log n) since the complement of B_out in B is O(log n). This is enough for the two-port residual-flow routing in the protected-extension argument, even though the odd cycle may lie near Z0. Thus we do not assume 3-connectivity survives deletion or that the odd cycle itself is far from Z0. It need only lie in the initial retained block, and miss the ball around the active endpoint, guaranteed by guard separation. The odd switch is protected throughout the later construction.

Run the closing bridge in H (not B0), adding Z0 to the polylog-sized forbidden chain support in the spectral estimate. Both anchors are far from Z0 as well as from the chain; the escape rays are inside the guard balls and miss Z0. The exponent of the size bound for the forbidden union is independent of K, so choose the spectral protection radius C_R log log n first and then K large enough to exceed it. The same positive-probability bridge avoids Z0. Its resulting closure lies in B0, so it is either automatically even with the base chain, or can be made even using the initial odd switch. The rest of the residue and length argument of the main construction applies unchanged.

The sum of the subdivision lengths can be arbitrarily large on the few exceptional edges: the cycle uses none of them. This does not repair a general sparse-cut extraction, since suppressing degree-two vertices may yield far more than polylogarithmically many altered edges, may lose fixed expansion, or may fail 3-connectivity. Arbitrary-weight lifting is false: setting every edge weight equal to three makes every weighted cycle length divisible by three.

# Limitations and verification

The reduction to cubic expanders is not a reduction of the full conjecture to the present theorem. A cubic graph may have an expansion constant tending to zero, and removing sparse cuts can make many edges acquire nontrivial lengths. An arbitrary weighted replacement is false: assigning weight three to every edge makes every weighted cycle length a multiple of three. The avoidance theorem concerns a sparse exceptional set, which is why it does not meet this obstruction.

The accompanying Lean source checks the theta residue identities, parity adjustment, residue coverage, exact-target assembly, and dyadic interval lemmas. The packet includes the Lean build receipt and arithmetic diagnostics. Numerical replays are not substitutes for the proofs of the probabilistic bridge or routing lemmas.

# References

1. H. Liu and R. Montgomery, “A solution to Erdős and Hajnal’s odd cycle problem,” *Journal of the American Mathematical Society* 36 (2023), 1191–1234. [arXiv:2010.15802](https://arxiv.org/abs/2010.15802).
2. T. F. Bloom, *Erdős Problems*, [Problem 64](https://www.erdosproblems.com/64).
