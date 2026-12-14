# Gordon's game: linear escape from every bounded reply menu

Research note, 14 Dec 2026. This is an obstruction to a class of strategies. It does not determine who wins the unrestricted Gordon game.

## Theorem

Use ordinary positions and additive increments in G=F_p. Initially the visited set V and the unavailable color set T are {0}. A move at x with color d requires d∉T and x+d∉V, and adds the color and the new vertex to these sets. Call two successive moves by the opponent and then the restricted player one round. Thus x denotes the position just before the opponent moves. The restricted player may be Black, or White with its initial move handled separately.

For every fixed positive integer K and ε>0, there exist c>0 and p₀ such that the following holds for every prime p≥p₀. For each nonzero d list at most K replies to an opponent's move d. The list may depend arbitrarily on d and p, but not on history. The opponent can force **at least cp unlisted replies on the same play** within the first εp plies. More precisely we work entirely in a shorter prefix in which a legal move always exists whichever side is moving. No part of the construction depends on a terminal position. The same conclusion holds after any fixed number of opening moves, or a preassigned o(p) moves, allowing the menu to be chosen afresh there.

This implies that a finite number of internal states, each assigning a single response to each possible opponent increment, cannot even suffice for universal legality through a fixed positive fraction of play on all large primes. State transitions could read the entire board. It does not imply a memory lower bound for a strategy that computes its actual response from the board, and it does not concern menus indexed by ratios to the preceding own increment.

## 1. Setup for contradiction

We may assume ε<1/4. If the assertion fails there is a sequence with p→∞ and strategies giving o(p) off-menu replies on **every** path through εp plies. Indeed the game with the restricted player minimizing and its opponent maximizing the number of violations in this finite prefix has a value by backward induction; absence of a uniform positive linear lower bound gives such a sequence. T and V have size t each, so at least p−2t colors are legal; the prefix exists on all paths. Take a deterministic restricted strategy. Random choices below are made only by its opponent and are used to contradict the universal property.

Remove duplicate entries for each d. Passing to a subsequence, select a set E of at least αp opponent colors for some fixed α>0, on which the number of distinct entries is fixed and each listed column f_i(d) has one of three forms:

* constant f_i(d)=b_i;
* constant sum q_i(d)=d+f_i(d)=a_i;
* both f_i and q_i have all fibers of size o(p) on E.

First retain a fixed number of entries by pigeonhole and order them arbitrarily but consistently per d. For each column, if the maximum fiber of f_i or q_i on the current domain has positive limiting superior relative to p, pass to a subsequence and restrict to such a fiber. Otherwise the column is diffuse as asserted. Previously obtained properties persist on subsets, and at most K restrictions occur. All constants and sets in G may vary with p. A zero reply or zero sum is always illegal and can be dropped. Let Q consist of the nonzero constant sums. Fix the resulting E,α and columns. Throughout this proof, the menus away from E are still the original menus.

## 2. A target-coverage lemma

The following mechanism applies even when the desired target vertices have no algebraic structure.

There exist fixed positive τ,δ, with τ as small in terms of ε,α as needed and 0<δ≤τ/20, such that the opponent can arrange

    |A∖V|=o(p)                                                    (1)

after ⌊τp⌋ rounds for **any** prescribed set of vertices A with |A|≤δp. The o(p) is uniform over A under the assumed strategies. We need this only when 4τ<ε and 10τ<α.

To prepare random fallback moves, on the entire original domain choose a set E₀ of at least 3p/4 colors where each reply occurrence is either in an image set H of size o(p), or has multiplicity ≤M for a fixed M. Here the multiplicity of b is the number of input colors listing b. Count **all occurrences**: for each j pass to a diagonal subsequence so that the number of occurrences of entries with multiplicity ≤j, divided by p, tends to a limit L_j. These limits increase to at most K. Choose M so the limit above M but still finite has mass <1/10. Taking a cutoff M_p→∞ sufficiently slowly, the number of occurrences with multiplicity in (M,M_p] is <p/5. Discard every row meeting one such occurrence. All entries of multiplicity >M_p lie in a set H of size ≤Kp/M_p, as required.

Take 0<τ<min{ε/5,α/20,1/[100(M+1)]} and δ=τ/20. When an unvisited vertex of A is legally attainable, play to it. This succeeds in at most δp rounds. On a failure, play a uniform random legal color in E₀, of which there are at least p/2. Let X be the set of starting vertices x at failures and U=A∖V at the end of these rounds. Then |X|≥(τ−δ)p−1, by distinctness of the visited vertices. Also

    U−X ⊆ T_final,                                               (2)

since each final residual vertex was unvisited at each failure.

On a failure with random input d, charge a point mass at d and one at every listed reply to d of multiplicity ≤M. Let F:G→R be the sum of these masses, and μ be the sum of the respective conditional expectations before the random choices (zero contributions on nonfailures). Then

    0≤μ(z)≤2(M+1)τ  for every z.

Use the Fourier convention F̂(ξ)=p⁻¹Σ_z F(z) exp(−2πiξz/p). Simultaneously on every frequency, |(F−μ)̂(ξ)|=o(1) with probability 1−o(1): for each fixed ξ the real and imaginary increments of the unnormalized sum are bounded martingale differences of absolute value ≤2(K+1), so a bound p^{2/3} and a union bound suffice. Consequently, even for retrospectively chosen U,X,

    Σ_{u∈U,x∈X} F(u−x)
      ≤ 2(M+1)τ |U||X| + o(p)√(|U||X|).                        (3)

This is the elementary convolution operator norm bound: the Fourier eigenvalues of convolution by F−μ with unnormalized counting are p times its Fourier coefficients.

Outside the support of F, all spent colors are covered by H, the o(p) initial or off-menu colors, and at most 2δp colors used on successful rounds. They contribute at most (2δp+o(p))|U| pairs to (2). If U had positive linear size along a subsequence, (2)–(3) would imply

    1 ≤ 2(M+1)τ + 2δ/(τ−δ) + o(1),

a contradiction. This proves (1), by fixing any realization satisfying the Fourier estimate. In particular no conditional independence of the restricted strategy's replies is assumed.

## 3. Small components after deleting a sparse set

Let Γ be the undirected graph on G with edges of displacement ±a, a∈Q. There is a set C⊂G with |C|≤δp/3 such that every component of Γ outside C has size at most a constant B depending only on K and δ. If Q is empty take C empty and B=1. Otherwise consider any induced subgraph and a ball of radius j in it. It has size at most (2j+1)^K, since each vertex in the ball is given by a walk using integer coefficients in [−j,j] of the at most K generators. Take an integer R so large that (1+δ/3)^R>(2R+1)^K. Some j<R has next layer of size at most δ/3 times the size of its ball. Keep that ball as one part and place its next layer in C; remove both from the current induced graph and repeat. No retained ball is adjacent to a later one. Summation gives the size estimate and B=(2R+1)^K works. Neither expansion nor random Cayley graph assertions are needed.

## 4. Blocking all diffuse replies simultaneously

Let k≤K be the number of diffuse columns. Select S⊂G by independent Bernoulli trials of fixed density β=δ/4. Write

    Z(x,d)=∏_{i diffuse} 1_S(x+q_i(d)),       d∈E;
    L(x,d)=Z(x,d)−β^k.

The mean of L is zero since the entries for a given d are distinct. Extend L by zero for d∉E. Consider both matrices

    M₁(x,d)=L(x,d),         M₂(x,y)=L(x,y−x).

There exists S with |S|≤δp/2 and both real operator norms o(p).

Indeed the fourth trace E tr((MMᵀ)²) is o(p⁴) for either matrix M. To see this, take four corners (x,w),(x′,w),(x′,w′),(x,w′). If the first corner uses random membership bits disjoint from those at the other three, independence and centering give expected product zero. For a fixed corner there are only o(p) choices in its row sharing any bit, by diffuseness of each q_i. In its column there are o(p) choices too: for M₁ each shared bit determines x′ given the other column index i; for M₂ the inputs at y are y+f_i(y−x′), so use diffuseness of f_i. Finally the diagonal corner can share a bit in O_K(p) choices total, since fixing its d′ and a column index fixes x′. Thus there are o(p⁴) possible contributing quadruples and entries are bounded by one. The fourth powers of the operator norms are bounded by these traces. Markov's inequality and ordinary binomial concentration prove the claim, including the vacuous k=0 case.

Fix such an S and apply §2 to A=C∪S. Let V₀ be the visited set at the end of that phase. Thus |S∖V₀|+|C∖V₀|=o(p). Now play a further ⌊τp⌋ rounds. At a starting position x, try to choose a legal d∈E satisfying

    x+q_i(d) ∈ S∩V₀    for every diffuse i.                     (4)

If this is impossible choose any legal move.

This succeeds on all but o(p) rounds. To verify it let T₁,V₁ be the final spent and visited sets, each of size ≤4τp+o(p). They are retrospective only for this verification. For any set X' of Ω(p) distinct starting positions, the number of pairs (x,d) in X'×E with Z(x,d)=1, d∉T₁ and x+d∉V₁ is at least

    β^k |X'| (|E|−|T₁|−|V₁|) − o(p²).

The total uses M₁ against X',E. The subtracted spent-color count uses M₁ against X',E∩T₁, and the subtracted spent-vertex count uses M₂ against X',V₁. In each case the centering error is bounded by the operator norm times p; no nonadaptive-set assumption is needed. Deleting tests where some x+q_i(d) lies in S∖V₀ removes at most k|E|·|S∖V₀|=o(p²) further pairs. The lower bound is still Ω(p²) by the choice of τ. Taking X' to be the starts of failed rounds would be impossible, since any such final-valid pair was legal at its own earlier move and satisfies (4). This proves the assertion.

## 5. Conclusion

At each successful move the restricted player cannot use a diffuse listed reply: its landing vertex is already visited by (4). Constant listed replies can occur at most K times in the entire phase because colors cannot repeat. Thus apart from o(p) rounds (failure, constant reply or off-menu play) the consecutive starting positions differ by an element of Q. They are all distinct. Only o(p) of these positions lie in C since the first phase covered C except o(p) vertices; allow also the single position at the start of the second phase. Discard the exceptional edges and vertices. The remaining contiguous runs number o(p)+1; each lies within one component of Γ outside C and has at most B vertices. This cannot account for ⌊τp⌋ rounds.

This contradiction proves the stated theorem. The selection of subsequences yields no practical value of c or p₀. The number of exceptional replies is forced on one path in the strategy tree, not on every path. This is not an assertion of a winning strategy once the menu restriction is lifted.
