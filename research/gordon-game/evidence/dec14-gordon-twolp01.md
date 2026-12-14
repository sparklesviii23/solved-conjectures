# Gordon game: two independent candidate moves, one-round balancing lemma

Research note. This is the static part of the proof in two01.md. It does not assume the mover of interest can pick the opponent's move. Instead the opponent chooses between two independent uniform legal proposals, seeing both full identities. The next player then responds, knowing the selected move only. The proof uses LP duality and ordinary Fourier analysis on prime fields. The constants are ineffective, which is immaterial for this asymptotic restricted-opponent result.

## 1. Notation and statement

Every average on G=F_p uses mass 1/p at each element. For a nonempty subset A write E_A for its probability average. All probabilities on small rows below refer to the individual proposal or chosen endpoints, not to thresholds on the field. Fix a lower density u>0. Let D,Q be unused nonzero increments and unvisited locations, of the same density r≥u (0 need not be available in Q). Write
     
    M_v = Q ∩ (v+D).

Call v regular when |M_v|≥r²p/2. Suppose the largest modulus of any nonconstant Fourier coefficient of either indicator is ≤2τ. In particular the fraction of irregular v is O_u(τ²), by expanding the convolution 1_Q*1_{−D} and applying Parseval.

At a regular v the opponent takes one of two independent uniform samples x from M_v. It may use the entire realized pair to choose, in any way. Write ν for its resulting conditional distribution, given everything before the samples. For every subset of row mass q, its chosen mass lies in [q²,2q−q²]. The spent cost is x−v. On regular resulting x the designated responder chooses a∈D and b∈Q with b=x+a, avoiding the newly spent cost x−v and the newly visited vertex x. Choices may be randomized conditional on x. We require that the responder's **unconditional subprobability** on regular x has each a-marginal and each b-marginal at most
     
    L/p,          L=100/r.                                     (1)

In addition require the responder's probability of each pair conditional on a given regular x to be at most p^(−1/2). The caps (1) themselves average over the current opponent move but not over prior history. At irregular resulting x the responder can play arbitrarily (or be stuck); count its contribution to the score below as zero. At irregular v count the *entire round* as zero. Uniform feasibility of (1) for regular v is proved below.

Let F,H be real score arrays on G bounded in modulus by 2. At regular v let V_v be the worst, over all allowed opponent laws ν, of the maximum expected score under (1):
     
    F(x−v)+H(x) + [x regular]·(F(a)+H(b)).                     (2)

The responder here can know the law ν. Let m=E_D F+E_Q H. We prove the following assertion for every fixed C0<∞.

**Lemma.** If m≥τ/2, and μ is any probability on v with every atom ≤C0/p, then for all sufficiently small τ>0 and all sufficiently large primes p (depending on τ,u,C0),
     
    E_{v∼μ} V_v ≥ τ/2.                                        (3)

The assertion is stable under the following perturbation. For each v, before playing the round, one may delete up to a fixed number of further labels from D and Q, and change the scores by o(1) uniformly for fixed τ as p→∞. The row tests can be made on the resulting sets at their resulting densities, and (1) on the resulting r. For this version one can use τ/3 on the right of (3). If the board perturbation depends on additional randomness accompanying v, take the worst perturbation. All estimates in the proof work unchanged along a contrary sequence with p taken large enough that all these errors are o(τ^4), and a bounded number of deletions always cost O(1/p) in any normalized bounded test. The estimates below are stated on the unperturbed sets to simplify notation.

The proof is in the successive-sequence sense: if the assertion fails for arbitrarily small τ and arbitrarily large primes for each, pass to a contrary sequence τ→0, p→∞ as fast as needed.

## 2. Averages and feasibility

For any bounded function f on D, the difference between E_{x∈M_v} f(x−v) and E_D f has mean absolute value over regular v under μ at most
     
    C_u,C0 τ (E_D |f|²)^(1/2).

Indeed the numerator before division by the row density is a convolution of the centered f·1_D with 1_Q, whose L² norm is bounded by Parseval and the maximum Fourier discrepancy of Q. The same is true on the Q side with column roles switched. The estimate applies to every fixed array, even one varying along the sequence but fixed before v. For bounded indicator families at countably many specified cuts, we can therefore arrange simultaneous convergence of the row distribution to the corresponding marginal distribution along a subsequence, outside vanishing μ-mass. Throughout the proof, statements of convergence in μ-probability involving countably many tests mean convergence on a growing finite list chosen by diagonalization. Irregular x have ν-mass O_u(τ²) for regular v by the row cap.

Fix κ>0 much smaller than u³, e.g. κ=u³/10000, taking u≤1. Let f=F−c_F, h=H−c_H where the constants are lower κ-quantiles under D,Q respectively. Thus the strictly negative sets have marginal mass ≤κ and the nonpositive sets have mass ≥κ. In each regular v row, apart from O_u(τ²)p exceptional a, the number of x∈M_v for which x+a∈Q is between r|M_v|/2 and 2r|M_v|. This follows by convolving 1_{M_v} with 1_Q and applying Parseval, uniformly for v. The same holds for b and b−x∈D. Exclude these exceptional labels. At every regular x the remaining choices with f(a),h(b)≥0 number at least r²p/4: start with |M_x|, remove the few exceptional labels, negative sets, and the used labels. Uniform choice there has marginals at most
     
    (4/(r²p)) · 2 · 2r =16/(rp),

using ν≤2/|M_v|. This proves feasibility with slack. It also gives a nonnegative centered reward after the first move. A sufficiently small absolute perturbation of r in these bounds has no effect.

## 3. Rescaling a hypothetical failure

For any random variable Z, denote by M(Z) the expectation of the maximum of two independent copies. For Z on a row we use the uniform row law, not ν. Put
     
    s=E_D f_+ + E_Q h_+,        n=E_D f_- + E_Q h_- .

Write s_v,n_v for their row analogues. For the first move, using that the minimum plus the maximum of two values is their sum, the centered score is bounded below by
     
    2 E_{x∈M_v}(f(x−v)+h(x)) − M_v(f) − M_v(h) + A_v,          (4)

where A_v≥0 is the sum of the two separate maxima expectations minus the maximum expectation of the sum. In particular A_v is at least the expected minimum of the absolute differences of the two scores on a strictly oppositely ordered pair of samples, counted as zero on all other pairs. The notation M_v(f) means the maximum expectation, not the set M_v.

If (3) fails along a sequence, then
     
    s ≳ τ,        n²=O(s),                                    (5)

after discarding initial terms. Indeed M_v(f)+M_v(h)≤2s_v−c n_v² with a fixed c>0: use the layer formula for the minimum of two negative parts and Cauchy–Schwarz on [0,4]. By §2 the means of s_v,n_v over regular v differ from s,n by O(τ sqrt(s+n)+τ²), and the same error holds in replacing the first linear term in (4) by its whole-field counterpart. In (2) reinsert the subtracted constants twice, paying O(τ²) for irregular rows. Together with the nonnegative centered response, the lower bound is
     
    2m − 2s + c' n² − O(τ sqrt(s+n)+τ²).

Absorb the square-root errors by an arbitrarily small multiple of s+n² plus o(τ). As 2m≥τ, this proves (5). In particular τ sqrt(s+n)=o(s).

From now on divide the centered scores by s, writing them as f,h again. Their combined positive expectation on the two original marginals is 1 and their absolute sizes are O(1/τ). Linear terms in (4) still cancel up to o(1) after division. Pass to limits of the marginal score distributions. No mass can escape to −∞ in these distributions: if a fixed positive fraction took arbitrarily negative values the mean of the maximum of two samples would tend to −∞, by §2 on every fixed cut, contradicting failure via (4). Nonnegative escape in *first moment* is allowed; write ℓ_f,ℓ_h≥0 for the respective losses of positive first moment to infinity, after taking subsequences for these moments. Denote the finite limiting laws by F*,H* and set ℓ=ℓ_f+ℓ_h. Then
     
    limsup E_μ [M_v(f)+M_v(h)] ≤ M(F*)+M(H*)+2ℓ.               (6)

For this inequality clip both scores to [−T,T]. The bounded distributions converge at continuity cuts; the positive excess costs at most twice its marginal mean, using §2 before division (error o(1)). Throw away the negative excess for an upper bound and take T→∞. In particular the two limiting maximum expectations cannot be minus infinity in a failure sequence. Row positive expectations s_v/s converge to 1 in L¹ under μ. We will show that the centered, rescaled response plus the ordering gain A_v strictly beats (6).

## 4. The transport price formula

For each regular v and its chosen ν, the optimal rescaled centered response on regular x is
     
    min_{l_a,t_b≥0} L I + E_{x∼ν}[x regular] S(x),
    I=E_{a∈G}1_D(a)l_a + E_{b∈G}1_Q(b)t_b,                    (7)
    S(x)=max E( f(a) + h(b) − l_a − t_b ),

where the maximum is over legal b=x+a with a probability distribution of individual atoms ≤p^(−1/2).

This is the finite linear-program dual, with a price for each marginal cap. Feasibility and the policy in §2 show the expression in (7) is at least (L−16/r)I, and in particular is nonnegative. Pointwise S(x)≥−4I/r² at every regular x by the same abundant nonnegative choices. For sufficiently small τ we can also use a constant 6/u² here to absorb all perturbations.

We will prove a lower bound on (7) along **any** sequence of typical v for the fixed arrays f,h, independent of the law ν. All requirements on typical v below exclude vanishing μ-mass and do not depend on ν or the prices. If (7) tends to infinity, no lower bound is needed. Otherwise I stays bounded along a subsequence; pass to I→I₀ and r→r₀. In particular we have a common bound S(x)≥−B on regular x.

The scaled positive tails that escaped in §3 force nonnegligible prices:
     
    I₀ ≥ r₀ ℓ.                                                (8)

To see this, for any a outside the O_u(τ²)p exceptional set in §2 there is a fixed positive fraction of x in M_v with b=x+a in Q, h(b)≥0 and t_b bounded by a fixed constant depending on u and the bound for I. Indeed the negative set is tiny, high prices can be excluded by Markov's inequality, and irregular x and the one or two forbidden coincidences have negligible cost. The ν-mass of these x is at least the square of this fraction. For a large fixed T₀ consider the set of such a with f(a)−l_a>T₀. If its size exceeds a sufficiently large constant times √p, averaging shows that with ν-probability bounded below by a fixed positive constant at least √p of them are usable together at the sampled x. Indeed the expected usable fraction is bounded below, and fractions are ≤1. Uniform choice among them shows S(x)≥T₀−O(1) there; elsewhere S≥−B, contradicting the bounded value in (7) for T₀ large enough. Hence f(a)−l_a≤O(1) except for O_u(τ²p)+O(√p) labels. Similarly h(b)−t_b≤O(1) off its exceptional set: for fixed b the equality b−x=x−v rules out at most one x since p is odd. The exceptional labels have total rescaled positive mass O(τ)+O(1/(τ√p))=o(1). Integrating over arbitrarily high positive tails proves (8).

## 5. A compact Fourier projection for fixed bins

Here are details of the only limiting transference needed. Regard f and h as lists of bins on D,Q respectively, using all rational cuts or a countable dense set of continuity cuts for F*,H*, with arbitrarily fine bounded subdivisions and arbitrarily long finite ranges. For each fixed bin, take its indicator on G, zero off the underlying set. Enumerate, as countably many sequences of frequencies, its Fourier modes of modulus ≥1/j for each j, for all the bins of both lists. There are at most j² for each list entry; pad if needed. Write π_p:G→T^ℕ for the map of these frequencies as phases t↦(ξ_i t/p)_i in the circle T=R/Z. Along a diagonal subsequence every fixed integral combination of these frequencies either vanishes eventually or never vanishes, and the uniform pushforward measures converge to Haar measure on a compact subgroup H of T^ℕ. For completeness the limiting characters have averages 1 or 0 according to those relations, the support lies on the subgroup defined by the relations, and translation by every member of that subgroup leaves all character averages unchanged. Finite trigonometric polynomials are uniformly dense in continuous functions, proving the assertion.

A fixed bin indicator A_i on D has pushforward weak limit with density α_i(z)≤r₀ relative to Haar on H, and similarly B_j on Q has density β_j≤r₀. This follows by domination by 1_D or 1_Q, whose pushforwards are r₀ times Haar by Fourier uniformity; disjoint bins have summed densities ≤r₀. Work on a subsequence where all countably many weak limits exist. The uniform row law on M_v also tends to Haar after projection for typical v: for any fixed character, the corresponding sum over M_v is a convolution against 1_D of the Q indicator times that character, with L² error O(τ) in v about its mean. The mean is negligible unless the character is trivial on H. Divide by the row density tending to r₀². A diagonal choice makes this hold for every fixed character for any typical sequence.

We use the following elementary consequence. If one factor B_j is a fixed bin, and W_p any uniformly bounded second factor whose pushforwards have limiting density w on H, then
     
    E_a W_p(a) B_j(a+x)

is approximated in L²(G) to arbitrary fixed accuracy by pulling back a finite trigonometric polynomial in π_p(x) approximating
     
    ∫ w(z) β_j(z+X) dz                                          (9)

in L²(H). Indeed truncate the B_j Fourier modes at a sufficiently small threshold: the omitted terms have L² norm at most this threshold times the L² norm of W_p by Parseval. Every retained mode is a coordinate in π_p and the corresponding W coefficients converge. The limit is (9), by its Fourier coefficients and the same tail estimate (or by testing every fixed character). The roles of the two factors can be exchanged, with the pullback sign adjusted. This approximation holds for any sequence of prices or additional cuts in W_p. Errors carry over to the uniform M_v law and to ν because their point masses are bounded by a fixed multiple of 1/p. In the same assertion one may multiply a factor by a fixed continuous function of its phase, using polynomial approximation or only including such a weight in W_p.

Under the row law, the variables π_p(x) together with any fixed finite list of these convolutions therefore converge jointly in distribution to the corresponding variables on H with Haar X. Under ν, on a further subsequence they converge to the same functions with X distributed according to a measure ν* on H satisfying
     
    ν*(E) ≥ Haar(E)²,      ν*(E) ≤ 2 Haar(E).

The inequalities follow for continuous tests or sets of null boundary from the two-choice rule and extend by regularity. Alternatively use the joint law of the two projected samples and selection: the former tend to independent Haar, the limit selects one of them. The omission of irregular x does not affect the limits.

## 6. The lower envelope of the price-adjusted response

Fix score bins inside [−T,T] with endpoints at continuity cuts (one can increase T slightly on either side). Let f_i,h_j denote their lower endpoints and use I₀ and B from §4. In computing a lower bound for S via these bins, truncate each price to 3T+B+1. If this changes any pair, its resulting bin-score minus truncated prices is below −B−1. For the averages used below, ignore all changed pairs and all pairs with adjusted bin-score ≤−B. If the resulting test average using all truncated scores exceeds −B by a fixed positive amount and its normalized denominator is bounded below, the retained weights still have a normalized denominator bounded below, since adjusted scores are ≤2T. Renormalizing raises the average, only unaltered pairs remain, and the new atom sizes are O(1/p), admissible. If the limiting test average is ≤−B the lower bound on S is automatic. Take weak limits of the restricted truncated-price measures, with densities α_i(z) l_i(z) and β_j(z) t_j(z). They are nonnegative and bounded by the corresponding truncation times the bin densities, and the sum of their integrals is at most I₀.

For a nonnegative continuous weight w on H (one may use restrictions of continuous functions on the ambient product), average the adjusted scores of all pairs a∈A_i, b=a+x∈B_j with weights w(π_p(a)). The loss from newly forbidden labels for fixed x is O(1/p) in each normalized weighted sum because there are boundedly many excluded pairs and the quantities are bounded. The limiting total weight and the limiting weighted sum of adjusted scores are, respectively,
     
    ∫ w(z) α_i(z) β_j(z+X) dz,
    ∫ w(z) α_i(z) β_j(z+X) [f_i+h_j−l_i(z)−t_j(z+X)] dz.       (10)

These are exactly the convolutions in §5: for the price on the second factor, the first factor is a fixed bin times a fixed continuous weight, handled by approximating that weight by characters and shifting the fixed bin's Fourier list.

Take a limiting joint law of X, all countably many such pairs of sums and S, allowing S=+∞, and assigning an arbitrary value ≥−B on omitted irregular rows. Use a countable dense family of nonnegative continuous weights. Using the preceding observation on tests with denominator bounded below and average exceeding −B by a fixed amount, S is at least the ratio in (10) whenever its denominator is positive. To justify this directly one may restrict the denominator to >1/j and pass to weak limits in the closed inequality of weighted sums for finite S; an infinite S is harmless. This implies, simultaneously for all bin pairs, the almost-sure lower bound
     
    S ≥ ess sup_z { f_i−l_i(z)+h_j−t_j(z+X):
                        α_i(z) β_j(z+X)>0 }.                  (11)

Indeed continuous nonnegative weights test all positive-measure subsets by regularity. This argument is why arbitrary adaptive prices do not require the row M_v to be Fourier-uniform at moving frequencies chosen by the prices.

We recall the support inequality on H that will be used. If two measurable subsets A,B of H have measures a,b>0, then
     
    Haar{X: ∫1_A(z)1_B(z+X) dz>0} ≥ min(1,a+b).                (12)

Here is a self-contained proof. On the prime group, Pollard's inequality says that for two nonempty sets E,F and 1≤k≤min(|E|,|F|), the sum over all labels of the number of representations as e+f, capped at k, is at least k·min(p,|E|+|F|−k). For reference see J. M. Pollard (1974), https://doi.org/10.1112/jlms/s2-8.3.460. For the proof take |E|≥|F| and induct on |F|. If the size sum is at least p+k, every count is at least k. If k=|F| count all pairs. Otherwise translate F to make the intersection with E have size s strictly between 0 and |F|. Such a translate exists since otherwise E would be invariant under a nonzero difference of F, impossible for a proper nonempty subset of a prime group. The representation function is the sum of the two representation functions for (union, intersection) and for the two disjoint remainders. If s≥k use induction on the first pair. If s<k count the first pair in full and use induction at k−s on the remainders, since the first representation function is everywhere ≤s. With m=|E|+|F| this yields s(m−s)+(k−s)(m−s−k)=k(m−k).

To transfer to H, first approximate the indicator sets on H in L¹ by continuous [0,1]-valued functions on the ambient product. Pull them back to the prime groups; rounding at 1/2 changes them in L¹ by at most twice the mean of f(1−f), arbitrarily small by the approximation. Their unrounded normalized convolutions converge in distribution to the corresponding convolution on H by polynomial approximation. Since convolution by a bounded function is L¹-stable and the truncation is Lipschitz, Pollard at k/p→λ<min(a,b) and increasingly accurate approximations gives
     
    ∫ min(λ,∫1_A(z)1_B(z+X) dz) dX ≥ λ min(1,a+b−λ).
     
Divide by λ and let it tend to zero. This proves (12) without any separate assertion about the topology of H.

## 7. Quantiles on a triangle

On the first bin list consider the distribution of f_i−l_i(z) with weights α_i(z) dz/r₀, of total mass t_f≤1. Use descending quantiles F'(u) for 0<u<t_f, with the same convention for H'(v), mass t_h. For almost every such u,v with u+v<1 the limiting score S in (11) is at least F'(u)+H'(v) on a set of shifts of Haar measure ≥u+v. Indeed take the projection to H of the bin-rank upper sets defining these quantiles. Their Haar measures are at least u,v by the summed density bounds in §5. Inequality (12) and (11) apply. For precision, define S₀(X) as the maximum of −B and the right sides of (11); it is measurable using the weighted integral ratios in (10). The shift assertion applies to S₀ as a function on all H, and S≥S₀ almost surely for the selected X.

If S₀^↓ is its descending Haar quantile, then (12) gives
     
    S₀^↓(u+v) ≥ F'(u)+H'(v)                                    (13)

for almost every such u,v (take a left limit of the quantile, irrelevant under integration). The smallest expected score obtained by choosing one of two independent Haar shifts is the mean of their minimum, namely ∫₀¹ 2w S₀^↓(w) dw. This lower bound also follows from the ν* inequalities in §5 or the limit-selection description there. If U,V are uniformly distributed on the open triangle U,V>0, U+V<1, their sum has density 2w while each has density 2(1−u). Thus the expected S is bounded below by the integral of the right side of (13) on this triangle, using −B wherever either rank is missing.

Lowering a list by its prices lowers its descending quantiles and their unweighted integrated loss is exactly the average price, with total for both lists at most I₀/r₀. Weighted by the triangle marginals this costs at most 2I₀/r₀. Before deducting prices, send bin mesh to zero and T to infinity. The integral then tends to M(F*)+M(H*). Here are details for tails. For an original quantile f^↓, bounded-bin quantiles on the represented ranks agree up to the mesh with f^↓(u+α), where α is the removed upper tail probability. Their full marginal integral has weight 2(1−u); after changing variables the extra weight costs at most 2α T=o(1) by integrable positive tails. The omitted end intervals in the original integral cost o(1) by finiteness of the two maximum expectations in (6). Omitting in addition the triangle part where the *other* rank is absent is harmless: on upper positive parts use their L¹ bound times that absent mass, on negative parts use the integrable weighted tails just bounded and first truncate to a fixed bounded range. The part with −B has vanishing area. By the lower bound on S and convergence in distribution we conclude that along the sequence of typical v,
     
    liminf (7) ≥ M(F*)+M(H*) + (100/r₀−2/r₀) I₀.               (14)

If I₀=0 one can also retain the full pointwise inequality (13) with the true limiting quantile functions in place of F',H'. Indeed every truncated bin price has zero integral, so it is zero on its positive-density support almost everywhere; take common subsequences for the countable bins, then let mesh and cutoff errors vanish at quantile continuity points. In this assertion use the maximum of the lower envelopes from all those bin lists, still pointwise below S almost surely for the selected X.

## 8. Why equality cannot persist

The bounds apply to every sequence of typical v. If needed, discard a vanishing mass of v to achieve all fixed tests in §5; the centered response and ordering gain are nonnegative at all other regular v, and the first-move terms were already bounded in aggregate in (4)–(6). By (8), (14) beats (6) strictly when ℓ>0. If ℓ=0, failure forces asymptotic equality: the centered response must converge in μ-probability to M(F*)+M(H*), with this number nonnegative, and E_μ A_v→0 in rescaled units. To see this, (14) gives the indicated lower bound along every typical sequence, while (4),(6) and presumed failure with m≥τ/2 give the reverse bound on the aggregate including the nonnegative ordering gain, up to o(1). A negative limiting sum is impossible by the feasible nonnegative baseline. Pick a typical sequence attaining the limit; (14) forces I₀=0 and equality in the integrated quantile inequality (13). In particular
     
    F*^↓(u)+H*^↓(v)=s₀(u+v)   almost everywhere on the triangle. (15)

Both descending quantiles must be affine with the same slope. For example apply the difference of the two distributional partial derivatives on the open triangle: the right side is annihilated and the derivative of the first one-variable function equals that of the second. On any interior product rectangle both are constant distributions with the same value; overlapping rectangles propagate this value throughout. The quantiles are locally bounded here, so this gives the stated almost-everywhere identity. If the common slope is zero both constants must be zero, because both limiting laws retain mass ≥κ in each of the closed half-lines at zero. This contradicts the total positive first moment 1 and ℓ=0. Hence the two laws are uniform on intervals of the same strictly positive length.

For these laws there is a strictly positive limiting ordering gain on a set of v of nonvanishing μ-mass, a contradiction. Choose a small fixed θ>0 with 10 C0 θ<1. Take the upper and lower fractions 1/2−θ of each law by continuity cuts, and use these scores to define four sets of costs and locations. Their projection densities on H, normalized by r₀, have integrals 1/2−θ and are bounded by 1. The set of v for which the first upper fraction meets the second lower fraction on the row with positive limiting correlation has Haar measure ≥1−2θ by (12); likewise with upper and lower interchanged. More explicitly, both normalized cross counts at v converge under *uniform* v to their convolution functions on H by (9), since these are fixed bin lists. The needed unbounded-tail indicator cuts can be added to the countable list at §5, or approximated by finite subdivisions. Thus for some fixed small positive threshold, both cross counts are above that threshold except on ≤6θ+o(1) of the field. This gives positive μ-mass of such v by the atom cap. Independent uniform samples from M_v then have a probability bounded away from zero to fall in opposite cross sets. On that event the ranking conflict has size bounded below by the positive separation of the cuts. This contradicts E_μ A_v→0, finishing (3).

The use of typical sequences, prices and compactness above is only a proof of a uniform finite one-round inequality; no player in the actual game is required to observe a limiting object.
