# Proof of Conjecture 7

Conjecture 7 in [Cusack, Powers and Bekmetjev, §6](https://cusack.hope.edu/Papers/DoppelgangersFinalPublishedVersion.pdf#page=6) says that the configurations listed in §6 are all the two-pebbling violations on their graphs \(G(i,j)\), for \(G\in S(t)\) and \(t,i,j\ge 0\). The result is true. In the subdivided graphs, the four arm sites in that list are the neighbors \(a_t,b_t,c_t,d_t\) of \(x\).

A violation is a stock \(U\) that cannot deliver two pebbles to its target and has score \(S(U)=|U|+|\operatorname{supp}U|>2\pi\). Use the graph notation of the source. The proof uses Theorems 3 and 4 and the constructions in §6 of the source.

## Reduction to thin L_t, no endpoint twins

Write π_0=2^{t+3}. The cited paper gives π(G(i,j))=π_0+i+j on the whole interval of graphs. Ignore additional edges over the thin graph L_t (with the same clique endpoint twins). The total order is ≤π, so any violation has empty root (a reserved pebble plus π others would solve), and therefore mass ≥π+2 as its support is ≤π−1.

At a twin clique containing the root, no other twin may carry a pair: this would give one directly for two, leaving π. Drop its other binary vertices, losing at most two score units per deletion. For any other endpoint clique of n members, collapse its piles to a single site with 2Σ⌊u_i/2⌋+1_{some u_i odd}. Any solution after collapse lifts. Use acyclic move counts (remove directed cycles, then execute topologically), sending any arrivals to an odd representative if possible and to an arbitrary one otherwise. Its clique mates may use their own original pairs to fund any external departures since the external neighborhoods agree. This gives exactly the packet capacity of the collapsed site.

The score loss at this clique is at most 2(n−1): for nonempty stock with an odd pile it is (#odd piles + #occupied piles − 2); if all piles are even and some occupied the loss is #occupied − 1. Thus the collapse of any violation is still a violation on thin L_t with π_0, at the same underlying root. A classification of all such thin violations suffices.

## Root v on thin L_t, t≥1

Put T=2^t, F=2T≥4, π_0=4F. The gate vertices e,f also denote their stocks. Each arm i∈{a,b,c,d} has vertices i_0,…,i_t, with i_0 adjacent to e for arm a and f for the other three. All three of b_0,c_0,d_0 are adjacent to a_0. Write

    W_i=Σ_{j=0}^t 2^{t−j} U(i_j),     S_i=Σ_j [U(i_j)+1_{U(i_j)>0}].

Then S_i≤W_i+1 and S_i≤2W_i. The first follows by charging the support at every j<t to the excess weight ≥1 there, leaving at most one unit for level t. Greedy collection along the arm toward i_0 gives ⌊W_i/T⌋ there. If M=⌊U(x)/2⌋, any M extra singletons can be distributed freely among the four i_t sites before collection.

Let m=e+⌊W_a/F⌋ and n=f+Σ_{i=b,c,d}⌊W_i/F⌋ count all full natural gate units. Let u be the remainder of W_a modulo F, and b≥c≥d the sorted three other remainders, each between 0 and F−1. For the two gates respectively consider decreasing lists

    (F repeated m times, u, 0, …),  (F repeated n times, b, c, d, 0, …).

To supply k units at a gate from x-packets, the required number is at most kF minus the first k entries of its list: full natural units are free, each arm remainder discounts one next supply, and further supplies cost F each. Let L be the largest savings among splits (4,0),(2,2),(0,4) of four desired gate units. These splits suffice to place two on v. Therefore failure implies M≤4F−L−1. The x-score is at most 2M+2, and the remaining nonroot score is at most (m+n)F+u+b+c+d+4−(F−2)(e+f) by S_i≤W_i+1 and gate score ≤2(e+f). Thus a violation requires

    Δ=2L−(m+n)F−u−b−c−d < 4−(F−2)(e+f).            (1)

If ⌊m/2⌋+⌊n/2⌋≥2 there is nothing to prove. Otherwise the following exhaustive table gives lower bounds from the available splits. In each row with m+n>0 except the last, Δ≥F, contradicting (1).

    (m,n)               L at least                       reason Δ≥F
    (1,0)               F+u+b+c                         u+b+c−d≥0
    (0,1)               F+b+max(c+d,u)                  b+|c+d−u|≥0
    (1,1)               2F+u+b                          u+b−c−d>−F
    (2,0),(0,2)         2F+b+c                          b+c−d−u>−F
    (2,1),(0,3)         3F+b                            b−c−d−u>−2F
    (1,2),(3,0)         max(3F+u,2F+b+c)                if b≥u use second; else first
    (3,1),(1,3)         3F+max(u,b)                    see below

In the last row Δ≥2F−c−d+|u−b|≥2, so e=f=0 by (1). Also c,d≥F−2 and u≥F−2 (if d=F−2 then b=c=F−1 and u=b; otherwise b=c=d=F−1 and |u−b|≤1). Since F−2≥T, each arm retains at least one unit of stock at i_0 after accounting for its ⌊W_i/F⌋ natural pairs there. In case (3,1), use two a_0 pairs to supply e and divert the third a_0 pair to any other arm's i_0. This combines with its residual singleton for the additional f supply, giving two at each gate. In case (1,3), use two pairs from the other arms for f and divert the remaining pair to a_0, supplementing its singleton to supply e a second time. This also solves.

Only m=n=0 remains. Here L≥max(u+b+c,b+c+d)=ΣW_i−w where w=min(u,d). Failure gives

    8F < S(U) ≤ 8F+2w−Σ(2W_i−S_i).

In particular w≥1 and the loss Σ(2W_i−S_i) is ≥Σ(W_i−1)≥4(w−1). Hence w=1 and the loss is at most 1. Each arm is nonempty; any pebble strictly before level t costs at least two loss units, so all stock lies at level t and each arm is singleton except for at most one double. If all singletons then M≤4F−4 and the strict score requires U(x) equal to 8F−8 or 8F−7. With one double M≤4F−5 and the score requires U(x)=8F−9. These are precisely the listed thin configurations.

## Lifting the v-root list back to endpoint cliques

Each thin score is 2π_0+1 or 2π_0+2. Thus total slack in the twin-loss bounds is ≤1, so the nonroot V twins all have one each (any vacancy costs two). If the thin x stock is odd, at least one X pile is odd. The loss slack in the X clique is twice the empty count plus the number of positive even piles. For the maximal thin score with four arm singletons, all X piles are odd except possibly one positive even pile; their total equals i+2π_0−7 or one less respectively. A positive even pile comes from deleting one from an odd pile ≥3. For the thin one-arm-double profile, no slack remains: every X pile is odd and their sum i+2π_0−9 arises by playing one move to that arm from an all-odd partition. If the thin x stock is even then every X pile is even and the thin score has no slack; the bound on loss therefore forces i=0, already listed. Conversely each maximal listed configuration is an actual violation by the source's Theorem 4 and §6 construction: all X packets can be supplied from one representative, and binary V twins do not aid reaching v; the other listed profiles are subconfigurations or descendants and pass the strict score. It remains to exclude every other thin root.

## Interior roots

A tree rooted at r, with initial r empty and incapable of delivering two, satisfies

    σ ≤ 2^d + Σ_i 2^{ℓ_i},                                       (A)

where the ℓ_i are the lengths in the longest-branch partition and d=max ℓ_i. Construct the partition from leaves up: at each vertex continue a longest incoming chain along the parent edge and terminate the others. Proof: for a nonroot subtree of height h rooted at u let F_u(p) be the largest subtree score with at most p exports along the parent edge in the greedy inward sweep. At a leaf F_u(p)=2p+2. At an internal vertex F_u(p)=Σ_y F_y(0)+2^h(2p+1) over children y: own stock plus exports from children is ≤2p+1, the largest child slope is 2^h≥2, and own stock has score at most twice its size. Allocate every unit of the allowance to a deepest child. This proves the recursion and F_u(p)=F_u(0)+2^{h+1}p. Here Σ_y F_y(0) is for all children. Inductively F_u(0) equals the sum of 2^length for the chains in the subtree including the outgoing parent edge; continuing a length h branch to length h+1 adds 2^h. At the empty root one additional export from a deepest child is affordable, proving (A). We only require a sufficient inward sweep on a spanning tree.

For t≥1, the following spanning trees all give (A)≤16q.

* Root e: attach x through arm a, all other arms through a₀, and use f→v→e. Root f: attach x through arm b, a₀→b₀, c₀,d₀→f, and e→v→f. Both have lengths (t+2,t+1,t+1,t+1,2), giving 14q+4.
* Root b_k (other two symmetric), 0≤k≤t. Use all of its own arm up to x, split the other three arms into indices 0,…,h at the core and h+1,…,t at x, where h=t−k. Use v→f→b₀, e→a₀→b₀ and c₀,d₀→f. At the x side lengths are t+1 and twice k if k>0, just t+1 if k=0. At the core side for h≥1 lengths are t+2,h+1,h+1,1,1, and for h=0 they are t+2,1,2,1. Thus (A) is 14q+4 when k=0, 10q+4·2^h+2·2^k+4≤13q+4 when 0<k<t, and 12q+8 when k=t.
* Root a_k. Use the same split with core edges v→e→a₀, f→b₀→a₀, c₀,d₀→a₀. The x side is unchanged. For h≥1 the core lengths are t+1,h+1,h+1,2,1 and (A) is 6q+4·2^h+6+2·2^k[k>0]≤16q. For h=0 the core lengths are t+2,2,1,1 giving 12q+8.

## Root x

For arm j put U_j=Σ_{l=0}^t 2^l C(j_l). Its contribution to σ is at most U_j+[U_j>0]. A further z pebbles injected at j₀ suffice to deliver floor((U_j+z)/Q) to x, by successive inward moves along the chain. This does not treat weighted stock as movable in reverse. Write A=U_a, B≥C≥D for the other three arm weights, S for the number of positive arm weights, E,F for stocks at e,f and e₊, f₊ for their positivity indicators. Let P=floor(C(v)/2); the v score is at most 2P+2, with equality only if C(v) is odd. The P gifts may go to e and f in any split.

Suppose two deliveries fail, while σ>8Q. At most one arm already reaches Q. By sending all gifts to e and using arm a, or all to f and using the heaviest of its three arms, we obtain the positive integer deficits

    m = 4Q−2A−P−E ≥1,     n₀ = 4Q−2B−P−F ≥1.

If B≥Q, then C,D≤Q−1 and m≥2Q+1 (otherwise one a delivery plus one B delivery wins). Substituting in the score bound gives

    1+S+e₊+f₊ ≥ A+B−C−D+m+n₀ ≥ Q+4 > 7,

impossible. Thus B<Q. Sending along B and C simultaneously through f now gives n=4Q−2B−2C−P−F≥1. The score inequality becomes

    A+B+C−D+m+n ≤ 1+S+e₊+f₊ ≤ 7.                             (B)

If E+2A≥2Q then arm a can deliver unaided, so P+F+2B<2Q and n≥2Q+1−2C. The left side of (B) is at least 2Q+2+A+B−C−D≥Q+3+A. Since Q≥4, equality would require A=0, contradicting S=4. If F+2B≥2Q, the analogous mixed win forces m≥2Q+1, again impossible. Thus both arms individually require some V help.

The mixed route using A and B therefore fails only if P+E+F+2A+2B<4Q. Hence m≥F+2B+1, n≥E+2A−2C+1. Using the first and n≥1 in (B) gives

    A+3B+C−D+F ≤ S+e₊+f₊−1.

But A+3B+C−D≥S and F≥f₊. Equality is forced throughout: e₊=1, F≤1, m=F+2B+1, n=1, A∈{0,1} and B=C=D∈{0,1}. From 1=n≥E+2A−2C+1 follows C>A, so A=0,B=C=D=1. The definitions yield P=4Q−5−F and E=2. Equality of the score upper bound forces C(v) odd. Move the pair at e to v; the resulting P+1 gifts to f give 4Q−4 pebbles at f, enough to send Q−1 to each of B,C. Their original unit plus these gifts deliver two to x. This contradiction proves the assertion.


## Finite base \(t=0\)

The vertex order is \(v,e,f,a,b,c,d,x\). When an empty target violates the score bound, the total mass is at least 10. For mass at least 16, use two disjoint groups of eight pebbles. The replay in [`replay.cjs`](replay.cjs) exhausts all remaining masses and all empty targets. It tests legal moves until the target has two pebbles or no completion exists. Before success the target cannot make a move. Every move decreases the mass by one.

The replay tests 1,039,872 placements. It finds six violations, all at \(v\): four arm singletons with eight or nine pebbles at \(x\), or one arm with two, the other three arms with one each, and seven pebbles at \(x\). These agree with the thin profiles above. Applying the endpoint argument proves the classification for all the graphs in the conjecture.
