# Volume-polar bases, binary repair, and the unrestricted visibility

For a POVM on complex dimension d write D_v(E_i)=v E_i+(1−v)tr(E_i)I/d. The unrestricted constants proved here are 16762430181391/25000000000000 in d=3 and 3506084815923/6250000000000 in d=4. The Hesse and flagged-Hesse global conjectures remain open. The gain comes from binary branches of the existing simulator. The restricted volume-polar protocol itself has substantial obstructions.

Run `python3 -IS /absolute/path/to/verify_repair.pyz` with assertions enabled. The archive contains its input data and its exact checkers. Search scripts use numerical packages only to propose matrices. Projective simulation throughout permits random labeled orthonormal bases and classical responses. This is the usual projective-simulability model. [Oszmaniec et al.](https://arxiv.org/abs/1609.06139)

## An exact zero infimum for the single-default rule

The inputs here are the supplied labeled Parseval frames, with arbitrary finite outcome count. The protocol first samples the prescribed full d-subset with probability equal to its squared volume. A single common default label is chosen for all binary repairs. Both the fixed-assignment and optimized-response versions have infimum zero. This conclusion depends on running the protocol directly on the labeled input. A simulator allowed to coarsen and then split has a different guarantee.

Let p=(e₁+e₂)/√2, P=pp*, t=K⁻² and ε=2t−t². Start with columns √ε p and (I−tP)e_j for j=1,…,d. They are Parseval since (I−tP)²=I−εP. Replace **every** column by m=K⁴ equally scaled copies. Every independent draw takes one copy of each selected original column. Common scaling cancels out of its polar. In the plane there are three possible pairs. The ordinary pair is positive definite, so its polar is the identity. For the other pairs, put the rare column first and interchange the two coordinates when necessary. The polar is a planar rotation with
|tan θ|=(√(ε/2)+t/2)/(1−t/2+√(ε/2)).
Consequently every polar column projector has absolute 12-entry at most δ=(√(ε/2)+t/2)/(1−t/2). Outside the plane the columns are coordinate axes. All phase and order choices preserve the claim about the absolute entry.

Let L be the full scaled polar contribution and R=D_v(E)−L. Positivity and summation imply tr L_rare≤ε after aggregating the rare labels. Therefore |(L_rare)₁₂|≤δε for arbitrary stochastic responses. For a nondefault label put a_i=||R_i||−tr R_i/d. The binary budget gives Σ_{i≠b}a_i≤tr R_b/d, as Σ R_i=(1−λ)I. The default remainder is automatically positive by the budget. Subtract the scalar top eigenvalue to bound |(R_i)₁₂| by d a_i. The default itself contributes at most tr R_b≤1/m. Thus the rare residual aggregate contributes at most 2/m, and in particular at most d/m for d≥2. The required off-diagonal is vε/2. Hence

    0 ≤ v ≤ 2δ + 2d/(mε) → 0.

Visibility zero is always possible using constant classical labels. At K=100 both dimensions have an upper bound below .021. This obstruction uses the binary budget and positivity together. The budget bounds all anisotropic repair by one label's residual trace. Polar positivity alone permits λ=0 at any trial visibility.

**Two-block repair on exactly these inputs.** On the qubit plane implement ε(vP+qI₂), q=(1−v)/d, in a branch of weight ε and send failure to ordinary label 2. Give each outside-axis label a constant plane branch of weight q. The two remaining ordinary effects are positive because label 2 originally had least plane eigenvalue q(1−ε/2)>ε at v=.99, K≥100 in d=3,4. They sum to a scalar and can be measured in their common eigenbasis. On the orthogonal coordinates sample the desired classical distributions. The direct sum is a projective measurement with responses. Split each output uniformly among its m copies. Thus the very family with raw floor zero passes .99 by a block simulation.

For frames reduced to at most d² outcomes the star protocol alone has a positive elementary lower bound. Choose a largest-trace default b and set λ=0. The budget reduces to (d−c_b)[1+(d−1)v]/d≤1. Since c_b≥1/d, the resulting lower bound is 1/[(d−1)(d²−1)]. Thus the unbounded-label zero infimum cannot be transferred to the reduced finite-outcome class.

If each binary branch can choose both labels, its feasible set is convex and closed under classical splitting. In particular it always attains 1/d. Sample i with probability c_i/d, measure the ray P_i and on failure draw j independently with probability c_j/d. The output effect is E_i/d+(1−1/d)c_i I/d. The exact arbitrary-frame infimum of the all-pairs rule remains open. The eight-outcome table entry below gives an upper bound below .720 in dimension three.

## Finite symmetric protocols

For each orthogonal transitive block let k be its dimension, n its label count and c=k/n. Under canonical assignments its unscaled polar effects are c[wP_i+(1−w)I_k/k]. On a tetrahedral plane every pair is equally weighted, with intended overlap a=(1+w)/2 for w=√(2/3), by the two-column polar formula. Tetrahedral symmetry fixes the complement eigenvalue. In the Hesse block the 72 independent triples have equal determinant, and each Gram has diagonal one and pair moduli 1/2. Its square has constant diagonal. Its three spectral projectors therefore have constant diagonal. For singular values h,m,l, the polar has common intended overlap a=((h+m+l)/3)². The Hesse stabilizer acts irreducibly on the two-dimensional orthogonal complement (the diagonal phase, coordinate swap and Fourier suffice). It fixes the ray, so its depolarizing parameter is w=(3a−1)/2=(1+4cos(π/9))/6. Indeed the Gram eigenvalues are 1+cos(π/9+2πj/3), j=0,1,2, by the cubic 4(y−1)³−3(y−1)=1/2. The three positive square roots sum to √2[cos(π/18)+cos(7π/18)+cos(5π/18)]=2√2 cos(π/18). This gives the stated w exactly. The verifier also isolates the three roots and checks w to 14 decimals. Orthogonal blocks factor in Cauchy–Binet. A sharp flag has k=n=w=1.

Write e=(1−w)/k, a=w+e and q=(1−v)/d. Per unit c, each canonical residual has eigenvalues v+q−λa, q−λe on the remaining block coordinates, and q off the block. Omit absent coordinates. Positivity and the sum of largest eigenvalues over all nondefault labels are finite linear inequalities in λ and v. The verifier intersects these half-lines for every inequivalent default, rounding the coefficients outwards for exclusion and inwards for construction.

For **one useful block and one flag** the optimized protocol, even with arbitrary pairs in the repair, has exact optimum V determined by

    k[(1−w)V+(1−kw)(1−V)/d]=1−w.

For the upper certificate use W_i=P_i−w I_k and W_f=0. Every polar column has its largest useful overlap on its intended ray. Indeed for a competing ray of overlap amplitude x=1/√(k+1), the squared competing overlap is at most (x√a+√(1−x²)√(1−a))²<a. Flag-column scores are zero. The full polar score is at most k(a−w)=1−w. A binary pair involving the flag scores at most 1−w. For distinct useful labels the upper score is 1−kw+√(1−x²)≤1−w, with equality in that inequality for the tetrahedral plane. These bounds follow by taking the positive part of the difference of the two witness matrices. The target gives the left side of the equation.

For attainment take λ=kq/(1−w), use intended plane assignments, and on the flag column report i with probability qc/λ for each useful label. Assign the remaining flag probability to the flag. The useful residual effect is c A P_i with A=V+q−λa. The displayed equation gives kA=1−λ. Individual ray tests with the common flag default implement all residuals. For Hesse without a flag use witness W_i=P_i. Its polar score is at most 3a=1+2w and any binary score is at most 1+√3/2. Canonical polar already attains w.

| Input | Canonical with one default | Optimized with one default |
|---|---:|---:|
| Hesse SIC | w = .793128413857… | same |
| Tetrahedron plus one flag | [.76742326,.76742366] | .767423461417… |
| WH orbit of (0,4,5)/√41 | [.753646,.753950] | [.782146,.782461] |
| Flagged Hesse | [.60978918,.60978958] | .750027338921… |
| Tetrahedron plus two flags | [.71220891,.71220931] | [.711923,.712252] |
| Two orthogonal tetrahedra | [.55304694,.55304734] | [.699203,.699572] |

For the last two inputs the two-plane fallback achieves h=1/(3−2√(2/3))>.73152. On each plane run the conditional D_w simulator with probability h (thin the sharp measurement if the plane consists of two flags). Otherwise select an own-plane ray with its half-trace probability. Report its label on success and an opposite-plane half-trace draw on failure. Orthogonal completion combines the plane measurements. The own signal is hw+(1−h)/2=h and the white coefficients on both planes agree. For two tetrahedra this can also be done by a *single binary pair* on that branch. Choose i,j independently in opposite planes. Project onto P_i⊕(I₂−P_j) for i and its complement for j. The polar branch is the canonical block polar. Both examples have exact optimized **and canonical all-pairs optimum** h. For the double flag keep the canonical flag columns. On the binary branch the sampled flag j can use the effect I₂/2 on its plane, which gives each flag the required extra qI₂, q=(1−h)/4. The binary branch acts on the useful plane by the sampled tetrahedral ray test. For the double-flag upper bound take W_i=P_i−wI₂ in the useful plane and zero on both flags. The polar and binary supports are at most 1−w as above; the target is 2[(1−w)v+(1−2w)(1−v)/4]. For the two tetrahedra use W_i=P_i−wI_own on each plane. Polar support is 2(1−w). Same-plane binary support is at most 1−w. On opposite planes the positive part of W_i−W_j has trace one, giving total binary support 2−2w. The target is (3−2w)v+1−2w. Both ceilings give h. Fixed-default feasibility is strictly weaker on these frames.

On two orthogonal tetrahedra the canonical failure at .60 comes entirely from the binary budget. The residuals commute with their intended ray projectors. At q=.1 and a=(1+w)/2, the outside-plane eigenvalues force λ≤1−7q/2=.65. The intended-ray eigenvalues force λ≥[(7/2)(.60+q)−1]/[(7/2)a−1]>.65. Both are necessary even if residual positivity is dropped. This isolates a budget failure without a cross term.

On flagged Hesse with **canonical** assignment, allowing all binary pairs increases the certified range to [.700581,.701284]. On the WH (0,4,5) orbit the corresponding range is [.780729,.781512]. On the qutrit tetrahedron-plus-flag input the canonical single-default construction already attains the optimized root: in its useful residual, the flag eigenvalue per unit c is q and A=q at the exact root. Binary tests with flag default can therefore also supply the flag term without increasing the required caps.

## Two unrestricted lower bounds

Use the contact formulation and the fixed Gram simulator from Mixed-bridge.md and Four-draw-primal.md. For a supporting tuple the contact weights satisfy Σc_iP_i=I. They may be chosen extreme in this linear system, so at most d² positive weights are needed, even for an input with many labels. Put π_i=c_i/d and s_i=tr A_i, with 0≤π_i≤1/d. Write s̄=Σπ_i s_i. The unnormalized projective score before recovery is (w−v)s̄. Deleting constant-output components increases this by v times their trace-weighted probability. The exact replay checks the fixed Gram positivity on the entire parameter domain. On a draw (i,j,j) with i≠j, the singleton effect dominates uI. The other repeated and coincident-label terms together recover at least M s̄ in the small trace-ratio regime. These estimates concern disjoint components of the same draw, with positive commuting binary remainder. Large trace ratio is handled separately by the greatest-contact ray and the least-trace fallback.

The singleton contribution, divided by 3u, is exactly bounded below by Σπ_i s_i G_i, with G_i=Σ_{j≠i}π_j². Put g=(1−1/d)²/(d²−1). Cauchy–Schwarz gives G_i≥g individually. When all traces are in [1,R],

    Σπ_i s_i G_i / s̄ ≥ g + [Σπ_i²−Σπ_i³−g]/R
                         ≥ g + [(1−1/d²)/d²−g]/R = g'.

The first inequality uses nonnegative G_i−g and s̄≤R. The second pads to d² labels and applies Jensen to x²−x³, convex on [0,1/d] for d≥3. The old proof used g alone. No polynomial coefficients change. The large trace-ratio strategy still passes since (1−v)(R+d−1)≥d at each new v. A zero contact trace gives a constant-label strategy. Therefore support separation proves the intermediate unrestricted bounds in the following table at w/(1−M−3ug').

| d | w | M | u | R | New visibility | Gain over previous fraction |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 74377460209/112500000000 | .013796 | .0004 | 7.12 | 19858781875803/29620881400000 | .000004951097805… |
| 4 | 28557092642133/51200000000000 | .005708 | .00012 | 6.12 | 485470574916261/865418926400000 | .000000700056911… |

A sharper bound follows by optimizing the *combined* recovery. With h_* the scalar weight on an identical triple, the extracted constant-label mass assigned to i is at least
3(h_*−m−j)π_i³ + 3(m+j/d)π_i² + 3uπ_i Σ_{j≠i}π_j².
Indeed the repeated-label draws contribute 3π_i² Σ_{l≠i}π_l(m+j tr(P_iP_l)), with j the tabulated slope. Tightness gives Σπ_l tr(P_iP_l)=1/d, and identical draws contribute 3h_*π_i³. Put A=3(h_*−m−j−u)>0 and B=3(m+j/d)>0. The guaranteed recovered fraction is

    3u Σπ_i² + Σ s_i(Aπ_i³+Bπ_i²)/s̄.

For a trial v take R=d/(1−v)−(d−1). Above that trace ratio the single-ray fallback already passes. Below it, rescale costs into [1,R]. For fixed π the second term is linear fractional in each s_i, with positive denominator. Its minimum occurs at endpoints in every coordinate. Pad with zero-mass labels to N=d² and let k be the number with trace R, z their total probability. For fixed k,z, averaging masses within each group decreases both terms by convexity of x² and Ax³+Bx². Hence it suffices to check p=z/k and r=(1−z)/(N−k), omitting an empty group. The interval of z is [max(0,1−(N−k)/d), min(1,k/d)]. Multiplying the remaining score by a positive common factor leaves the cubic

    [w−v+3uv(zp+(1−z)r)] [1+(R−1)z] + v[Rzp(Ap+B)+(1−z)r(Ar+B)].

The checker proves strict positivity for every k and all z by exact cubic Bernstein subdivision. In the code h_*=1/3+a(3−3/d)+b(1−1/d²), with the original fixed Gram coefficients a,b. The ququart extra four-draw signal raises w and leaves the extracted repeated-label masses available, as checked in the prior certificate. The constant positivity proof uses 46 leaves in d=3 and 69 in d=4. At a visibility larger by 2×10⁻¹⁴, an explicit rational z violates the same scalar test at k=4 or 8. Trace ratios slightly below R also violate it by continuity. This brackets the limit of this trace-and-mass estimate, while the unrestricted visibility can be larger.

| d | Final unrestricted bound | Gain over previous fraction |
|---|---:|---:|
| 3 | 16762430181391/25000000000000 = .67049720725564 | 0.0000703232021 |
| 4 | 3506084815923/6250000000000 = .56097357054768 | 0.0000082920400 |

The previous fractions are 74377460209/110940450000 and 40052023341/71398400000. Refining and coarsening recovers arbitrary ranks and outcome counts. The argument uses no reality, equal-trace or proximity assumption.

A genuine polar hybrid also strictly improves on both old bounds. For v the new bound, take any h<v and λ=(v−h)/(d−1+v). Let L_i be the unscaled canonical polar. Cauchy–Binet with a marked column gives tr L_i=c_i, hence 0≤L_i≤c_i I. For h≥0 the residual input D_{1/v}(D_h(E_i)−λL_i)/(1−λ) is positive since its scalar reserve dominates λc_i/v, by the definition of λ. The effects sum to I. Running the universal simulator on this residual and adding the λ polar branch achieves h. The verifier takes h halfway between the old and new bounds. This establishes strictly positive polar mass without attributing the improvement in v to polar steering.

## Determinant and the minimax problem

Let K be the convex hull of the tuples M/(Σs_i tr M_i) over labeled PVMs. Normalization of any simulated tuple belongs to K by reweighting its constituent mixture by the denominators. With u the universal bound above choose N_i=D_u(E_i)/(Σc_js_j). Then
Q_i N_i Q_i = c_i(1−u)Q_i/[d Σc_js_j]. This gives the unrestricted minimax upper bound (1−u)/d for the weighted sum of the *largest* complementary eigenvalues in both dimensions. In d=3 the determinant is the square of this labelwise scalar. In d=4 it is the cube. The proof supplies a strategy in K for every trace slice. The bound on u is inherited from the preceding theorem.

The preceding inverse-noise construction also gives an exact **polar plus spread** mixture at every h strictly between the old and new unrestricted bounds. Use the requested diagonally weighted polar in place of the canonical L. Its basis changes, but its inclusion probabilities and hence tr L_i=c_i are the same. Set F_i=D_{1/u}(D_h(E_i)−λL_i)/(1−λ), with λ=(u−h)/(d−1+u), and use the unrestricted projective simulation of D_u(F) as the spread. Both branches have the same trace marginals. Consequently their normalized mixture has precisely scalar complementary compression with eigenvalue (1−h)c_i/(dΣc_js_j), label by label, for arbitrary phases and positive traces. This gives a positive determinant on every positive label and an explicit input for the spread simulator. The existence of the projective decomposition of the spread uses the unrestricted inclusion theorem above.

Positive determinant by itself gives no uniform gain. For a two-dimensional positive compression X with eigenvalues a,b, adding tI raises the largest eigenvalue to a+t and the determinant to (a+t)(b+t). In a convex mixture with the scalar strategy both eigenvalues move affinely, hence so does the largest one. In addition, rescaling all s_i rescales every normalized strategy inversely, which precludes an absolute determinant floor independent of the trace normalization.

There is a quantitative obstruction on a fixed trace slice. Use the tetrahedron-plus-flag contact tuple and the positive anisotropic exposing costs from Three-avenues.md. Write Q for the plane, F for the flag, A_i=v_E(Q−P_i)+fF, A_f=zQ, s=v_E+f, with the algebraic v_E=.79845220447136… and f,z defined in the replay. The weighted polar on this symmetric input selects equal-weight tetrahedral pairs with the sharp flag. Its useful complementary compression has only the in-plane perpendicular eigenvalue, hence determinant zero. Its normalized visibility against these costs is

    v_pol=1−3v_E(1−√(2/3))/(2s+2z).

The exact optimal anisotropic visibility is v_E. Therefore any mixture retaining normalized mass η of this specified polar branch, with *arbitrary* spread in K, has worst-anisotropy visibility at most v_E−η(v_E−v_pol), where v_E−v_pol>.00236228772. This tests the moving spread as well as the fixed polar. A tilted tetrahedral pair can repair this directional imbalance: for common flag weight t on each useful column, its symmetrized useful compression per unit input trace has eigenvalues [1−(1+x)t−√(1−x²)√(1−2t)]/2 and t, x=1/√3. They coincide at t=(1−v_E)/3 by the tilted-pair quadratic. In general with ℓ sharp flags, t=ℓq and k=2+ℓ(1+x), the positive quantity 1−kq satisfies (1−kq)²=(1−x²)(1−2ℓq), exactly the defining quadratic for q. The obstruction applies to forcing a prescribed unmodified polar branch at optimum on this trace slice. It does not exclude all larger universal constants.

The ququart analogue gives a larger certified loss. Use the tetrahedron and two sharp flags and the exact optimal supporting witness from the two-flag calculation, with b=−4/5. Set q=(1−v_E)/4, t=2q, g=(1−x+√(1−x²)/√(1−2t))/2, z=v_E+b+q(1+2g), f=−b−q(1+2g)−v_E g and s=v_E+2f. Both f and z are strictly positive. With Z=zQ, take costs A_a=Z−D_{v_E}(W_a). Each flag costs zQ; each useful cost is v_E(Q−P_i)+f(I−Q). On any labeled basis its unnormalized score at v_E equals v_E times the original witness surplus above tr Z. Thus its optimal visibility is exactly v_E=.78558330492978…. The prescribed planar polar has normalized visibility 1−4v_E(1−√(2/3))/(2s+4z). Its deficit exceeds .00718690872 per unit of retained normalized polar mass against arbitrary spread. The original useful complementary compression has rank one on a three-space. The tilted pair spreads its total flag weight 2q equally over the flags and makes the in-plane eigenvalue q as well.

## Certificate arithmetic and stress tests

The test grid contains three unequal-trace complex draws at each n=4…9 in d=3 and n=5…16 in d=4. Additional searches move on the Parseval manifold. The optimized-response screen uses a smooth maximum only to propose upper witnesses. The tables from frame_replay use exact arithmetic throughout the certificate gates.

The named Fourier fixtures are the exact central/flag/Fourier frames of Directional-operator.md with ε=10⁻³⁰. The verifier encloses the required primitive root using 1+2Σ T_j(x)=0 for j=1,…,(m−1)/2, and matches the components. Cyclic modulation is transitive on ring defaults. For WH and the tetrahedral direct sums the stated exact symmetries transport defaults. For generated frames the mathematical input is the stored rational frame whitened by the positive inverse square root of its frame operator. The checker bounds the whitening error, unequal traces and connectivity of the overlap graph. Connected spanning rays imply irreducibility.

Let e_f bound Frobenius frame perturbation from the integer proposal. Cauchy–Binet identifies the vector of minors as the exterior product of d frame columns. Telescoping and Cauchy–Schwarz bound the sum of absolute changes in squared minors by [1+(1+e_f)^d]d(1+e_f)^(d−1)e_f≤4d e_f here. The checker adds the exact mass discrepancy of all proposed minors, including omitted subsets. For each retained subset let U₀ be the rounded polar and V₀ its exact unitary polar. Bound ||U₀−V₀||_F by dη using the row norm of its Gram defect η. For a Hermitian approximation H to U₀*T, integer elimination proves H>μI. Optimality of the polar U then gives ||U−V₀||_F≤2||T−V₀H||_F/μ. A trivial bound is used for negligible or poorly conditioned draws. Mass and orientation errors are summed before checking the binary inequalities.

Every stochastic response row sums to one exactly. On each nondefault residual the checker verifies both PSD inequalities after subtracting the full error allowance. A contraction toward the trace-weighted white POVM supplies additional slack if needed. For all-pairs lower certificates the archive supplies explicit PSD effects 0≤X_ij≤w_ij I and reserves a star of binary branches to implement the exact residual. For planted qutrit bases the first column is aligned with the exact input ray after unitarization. If the projector error of that line is δ, a two-plane rotation aligning it has norm distance at most 2δ from identity, so each projector changes by at most 4δ. On the complementary plane the remaining pair is an ONB. This construction permits a separate planted line on each draw.

For a fixed-default upper witness subtract W_b. A binary branch scores at most max_i tr (W_i)_+. An all-pairs branch scores at most max_ij [tr W_j+tr(W_i−W_j)_+]. The verifier upper bounds the positive-part traces with integer PSD majorants. The optimized polar score is Σ_S q_S Σ_col max_i tr(W_i P_col). For canonical assignments the chosen label replaces the maximum. Use the larger binary and polar supports and the exact whitening/orientation allowance to bound the target visibility. Canonical upper cuts additionally evaluate fixed Rayleigh vectors, reducing necessary PSD and budget tests to incompatible half-lines in λ. These tests optimize over every default. A star or all-pair exclusion bounds only that protocol. A planted-block lower bound is an actual projective simulator for the input.

## Adversarial and high-error frames

The intervals below are outward-rounded rational certificate bounds. A single fallback entry is a certified achievable visibility. The refined operator fixtures use the rounded and whitened representatives identified in the verifier. The three Fourier fixtures use the original algebraic inputs. The additional axial benchmarks, including the .01, .2, .5 and .9 grid and both cost-axis stress examples, appear in verified_results.json. The smallest qutrit canonical value among those axial cases is in [.504997,.505300] at c=.01.

| Frame | Canonical, single default | Optimized, single default | Optimized, all pairs | Planted block |
|---|---:|---:|---:|---:|
| minframe3 | [0.509133, 0.509448] | [0.798110, 0.829771] | — | — |
| minframe4 | [0.294000, 0.294276] | [0.651729, 0.668712] | ≤ 0.707152 | — |
| random-3-9-0 | [0.569803, 0.570033] | [0.651298, 0.651564] | [0.752243, 0.752998] | ≥ 0.872695 |
| random-4-10-0 | [0.431418, 0.431691] | [0.536799, 0.537016] | [0.629283, 0.704195] | — |
| adv3 | [0.524275, 0.524487] | [0.687124, 0.687406] | [0.719020, 0.719741] | ≥ 0.795431 |
| adv4 | [0.334280, 0.334581] | [0.560688, 0.583582] | [0.612492, 0.653937] | — |
| random-4-13-2 | [0.334253, 0.334553] | [0.658180, 0.687233] | ≥ 0.669050 | — |
| random-4-16-0 | [0.348389, 0.348601] | [0.540668, 0.578052] | [0.609719, 0.671267] | — |
| fourier-3-200 | [0.691386, 0.691665] | [0.857087, 0.857457] | — | — |
| fourier-3-908 | [0.689674, 0.689999] | [0.725273, 0.725565] | — | ≥ 0.854956 |
| fourier-4-200 | [0.688416, 0.688792] | [0.855632, 0.858210] | — | — |
| opordinary3 | [0.516587, 0.516799] | [0.798227, 0.798615] | ≥ 0.903474 | — |
| opweighted3 | [0.543794, 0.544040] | [0.707616, 0.707904] | ≥ 0.779808 | — |
| oprepaired_pgm3 | [0.530799, 0.531017] | [0.668186, 0.668456] | [0.787573, 0.788363] | — |
| opordinary4 | [0.462970, 0.463161] | [0.638259, 0.638973] | — | — |
| opweighted4 | [0.455334, 0.455592] | [0.642082, 0.716797] | — | — |

The V1-directed search used 120 local proposals per dimension. Its seven-outcome qutrit and thirteen-outcome ququart endpoints regain the respective targets just by optimizing polar assignments. On the nine-outcome and ten-outcome examples with the lowest certified V2 upper endpoints, changing the common default to all binary pairs regains .75 and .60 respectively. In the eight-outcome qutrit case, even all binary pairs certify an upper bound of .719741. Allowing a contact line and a separately chosen basis on its complement achieves .795431 on that same exact input. The ququart all-pair infimum is at most .653937 from the sixteen-outcome example. The numerical screens rank proposals; no claim of an ordering of every unsolved screen entry is used.

The exact infima with independent binary pairs, the thresholds of the individual irreducible frames over *all* projective simulators, and unrestricted .75 in dimension three or .60 in dimension four remain open in this work.
