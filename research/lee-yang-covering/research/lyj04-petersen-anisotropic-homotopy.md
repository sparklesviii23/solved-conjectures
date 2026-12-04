# Petersen triples: every nonnegative field, heterogeneous coupling orthant

Proof and exact replay, 2026-12-03. Restricted result only, not the finite Lee–Yang covering conjecture. The connected-cover orbit enumeration is shared with LYJ01; this calculation instead uses zero-field correlations and controls a continuum of nonuniform directions (including zero coordinates) and coupling strengths.

## General criterion

Let G be the base and H a connected m-sheeted cover. Both have ferromagnetic Ising couplings and external field direction λ≥0, not identically zero, lifted from G to H. Write S=Σλ_i. Write X_i=m⁻¹Σ_{x in fibre i} σ_x. At zero field set K_ij=E_H[X_i X_j]. Suppose each K_ij ≥ κ>1/2. Then for EVERY direction λ simultaneously,
t_H/t_G ≤ 2 arccos(1−1/κ)/(mπ) < 2/m.
In particular, this is strict ordering whenever m≥2. The condition, hence the conclusion, persists when any individual ferromagnetic edge coupling on the cover is increased. The physical problem lifts the base couplings, which is an allowed instance.

Proof: on the base, |Σ λ_i σ_i|≤S, so t_G≥π/(2S) by strict positivity of every spin-pair cosine for t below the bound. Equality is possible if the base field sits at a single site, which is why we use ≥, not >. On the cover, Y=Σ (λ_i/S) X_i is in [−1,1], and E Y²=Σ (λ_iλ_j/S²)K_ij≥κ. For u∈[0,π], |x|≤1, concavity of sin on [0,u/2] gives sin(u|x|/2)≥|x| sin(u/2); hence cos(ux)≤1−(1−cos u)x². At u=arccos(1−1/κ), the normalized partition function at t=u/(m S) is E cos(uY)≤0. It is positive at zero, so contains a zero no later. Combining with the base floor proves the ratio. Positivity and coupling monotonicity of zero-field two-point functions are standard GKS, equivalently the order-two case of Theorem 2.10 in Y. Watanabe, https://arxiv.org/html/2612.02542v1. No monotonicity of a difference of base/cover roots is claimed or needed.

## Petersen certificate

With the Petersen base labeled by the two-element subsets of {0,1,2,3,4}, edges joining disjoint subsets, and m=3, at equal J=log 2 exact integer elimination gives
κ = 42991772712183000000000000000 / (9 · 8581771989667000000000000000)
= 0.5566290552159447… > 1/2.
Minimum attained by representative 3, base pair (0,2). There are 46,466 transitive voltage tuples of 46,656 on a fixed spanning-tree gauge, condensed to 133 representatives by the S5 base relabelings and S3 sheet relabelings. For each representative, check all 55 unordered base-vertex pairs with repetition, 7,315 checks total. All pass. Thus for arbitrary independent finite J_e≥log 2 on the 15 Petersen edges and for all nonzero directions λ≥0, every connected triple cover satisfies t_H/t_G ≤ 0.5288884153797707… (exact constant as above). The decimal is illustrative, not the certified upper endpoint. Disconnected nontrivial triples split as a two-cover and a trivial component and satisfy strict comparison by Watanabe's established two-sheet theorem; do not extend the numerical ratio to them automatically.

## Exact replay

JS/Node verifier: lyj04-petersen-field-correlations.js. The equal-spin local edge weight is 4, opposites have weight 1. In a dual polynomial ring with x²=y²=0, insert (1+x σ_j 1_{j in fibre i})(1+y σ_j 1_{j in fibre k}) at every fine vertex. Exact integer variable elimination returns its four coefficients [Z,0,0,Z·9K_ik]. The xy term in individual vertex factors is ESSENTIAL on coinciding fibres to include repeated spins correctly. The code checks vanishing odd coefficients, denominator positivity, and 2 coefficient_xy>9Z. At least one representative per labeled orbit is guaranteed by closure under the relabelings, orbit coverage count, and an independent count of nontransitive tuples (= 3(2^6−1)+1 =190, from 3 transposition subgroups). Completeness needs only that the relabelings preserve the model, not that they exhaust Aut(Petersen). Exact decision data computed by the verifier.

## Boundary

The argument controls all directions through the nonnegative weight product in E Y². It does NOT prove arbitrary positive couplings, arbitrary triple-cover bases, nor higher sheet counts. Raw numerical sign values at a single common-field direction alone do not control the boundary of the field simplex; the 55 bilinear estimates per representative are what remove that obstacle. The second-moment sufficient condition is not necessary for first-zero ordering.

Independent checks and extension. Eulerian high-temperature expansion over all 65,536 cycle-space elements at the minimizing (rep,vertices)=(3,0,2) independently returns 1408754408232812544000000000000000/2530867541016674304000000000000000, exactly equal to κ (included in the verifier). For a larger domain reaching below log 2, the second certificate lyj04-petersen-temperature-19-over-5.js replays the same 7,315 covariance tests at J=(log(19/5))/2 with edge factors 19,5. The minimum, again representative 3, fibres 0,2, is 137017942056406475432780510657635416074207555230788885676032 / (9 · 29838138729602207318738040786853622571348801791616664731648), approximately 0.5102267243278591. Hence the strict comparison (all directions, arbitrary heterogeneous couplings) extends to J_e≥(log(19/5))/2 for all e, including through the previously unresolved equal-log-2 endpoint. Parameters below that region remain outside this certificate.
