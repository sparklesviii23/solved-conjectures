# Higher-outcome frames and exact tetrahedral benchmarks

For a rank-one POVM E write D_v(E_i)=vE_i+(1−v)tr(E_i)I/d. Two separate results apply to the three unresolved outcome counts. All finite inequalities and the continuum cover are checked by master_ladder.py using its embedded integer data and the Python standard library.

| Dimension | Labels | Lower bound throughout the cyclic family below | Upper bound on the infimum over all frames with this count |
|---|---|---|---|
| 3 | 5 | 0.82 | 0.79845220447136… |
| 3 | 6 | 0.81 | 0.79845220447136… |
| 4 | 6 | 0.82 | 0.78558330492978… |

The upper bounds also apply to the infima restricted to irreducible extremal frames. The upper-bound examples lie outside the cyclic families in the table. The full unrestricted lower bounds at the Hesse thresholds remain open.

## Exact threshold of a tetrahedral qubit with one or two orthogonal flags

Take the four tetrahedral qubit effects P_i/2, with distinct Bloch vectors having dot product −1/3. Append ℓ orthogonal flag effects of rank one on separate labels, where ℓ=d−2 and d is three or four. Write F for the whole flag-space projector. Define

    x=1/√3, h=√(1−x²), k=2(d−1)−ℓ(1−x), L=2k−2ℓh²,
    q=(L−√(L²−4k²x²))/(2k²), p=ℓq,
    g=(1−x+h/√(1−2p))/2, b=−4/5.

The exact threshold is 1−dq. This is strictly between 0.79845220447136 and 0.79845220447137 for one flag, and strictly between 0.78558330492978 and 0.78558330492979 for two flags.

**Attaining basis.** Take two tetrahedral rays, choose phases so their overlap is x, and let e₊,e₋ be their normalized sum and difference. The rays are √((1+x)/2)e₊ ± √((1−x)/2)e₋. Select one active flag direction f uniformly from the ℓ flags. The two useful basis columns are

    e₊/√2 ± [√(1/2−p)e₋ + √p f].

Their unit completion in this three-space is √(2p)e₋−√(1−2p)f. Assign it the active flag label. Append the other flag direction when ℓ=2. Assign that spare column its own label with probability 1−2q and the active flag label with probability 2q. Average over flag signs and the tetrahedral rotation group, implementing the same rotations on useful labels. The total useful ray score for the two columns is

    H(p)=1−(1−x)p+h√(1−2p)=2(1−(d−1)q).

The last equality follows from the quadratic defining q, with 1−kq positive on the verified root interval. Each useful effect has trace 1/2. Its restriction to every flag line is q/2 by the average. Its plane block commutes with the threefold stabilizer of the target ray, so its two eigenvalues are determined by its plane trace and its ray score. They are exactly those of D_v(P_i/2). For each flag label the plane block is qI₂ by tetrahedral invariance and its trace. In the two-flag case the spare-column rule places mass q on the other flag input, and normalization fixes the own-flag entry. This verifies all labeled target effects including both separate flags.

**Supporting witness.** Set each useful W_i=P_i+bI+gF and all flag witnesses to zero. At the attaining basis the score is T+2b with T=H(p)+2pg. Write r for the number of useful columns in an arbitrary labeled basis.

* For r=0 or 1 the score is at most max(0,1+b). For r=2 with a repeated useful label, the sum of its two largest eigenvalues before adding bI is 1+g.
* For r=2 with distinct labels, compress the two assigned effects to the qubit plane. Symmetrize under swapping the two rays and labels, and under complex conjugation in the real sum/difference basis. Write z for their common flag trace. The two compressed effects have equal plane diagonal a,c and opposite real off-diagonals ±t, with a+c=1−z, a,c≤1/2, and |t|≤√(ac). Their sum is at most I. Their ray score is at most (1+x)a+(1−x)c+2h√(ac). For z near p the unconstrained optimum in a at fixed sum is (1−z)(1+x)/2>1/2, since p<x/(1+x). The constrained maximum therefore uses a=1/2 and equals H(z). Over the full interval 0≤z≤1, the maximal score of this relaxed compression problem is concave because its matrix feasibility set is convex with affine trace slice. At p its tangent has slope H'(p)=−2g, so its value everywhere plus 2gz is at most T.
* For r=3 let S be any tetrahedral triple containing the distinct useful labels in the basis. If B_j is the qubit compression of useful column j, then ΣB_j≤I₂. Before adding 3b the score is 3g+Σ tr[(P_j−gI₂)B_j]. The mean Bloch vector s of S has length 1/3 and distance 2√2/3 from every member. Thus Y=[(1+2√2/3)I₂+s·σ]/2 dominates all the selected P_j by the Bloch eigenvalue formula. Y−gI₂ is positive by the interval check. The bound is 1+2√2/3+g.
* For r=4 the same argument with Y=I₂ gives the upper bound 2+2g before adding 4b.

The verifier checks that all competing scores are below T+2b. The target useful signal score is 2(v+q)+2b+2ℓqg for q=(1−v)/d. Its slope in v is strictly positive. This proves the unrestricted threshold for each benchmark, including comparisons against higher-rank projective strategies and randomized labels.

Splitting a qutrit flag into two proportional labels preserves its threshold by classical splitting and merging. For each count the same upper bound holds on the infimum over irreducible extremal frames. Indeed on the complex Stiefel manifold of n-by-d isometries the product of all off-diagonal Gram moduli squared and the determinant of the Hilbert–Schmidt Gram of the rank-one effects is real analytic. It is not identically zero for n≤d². Begin with d independent coordinate ray projectors, extend by independent pair superposition projectors with relative phases 1 or i up to count n, perturb to generic spanning vector rows and whiten. Independence survives invertible whitening. For clarity, nonvanishing of each individual whitened off-diagonal is a separate analytic condition, witnessed by any rank-d projection with a nontrivial plane rotation between the two given coordinates (one initially inside its range, one outside). On the connected Stiefel manifold the simultaneous nonvanishing locus is dense. These frames are extremal by projector independence and irreducible by their connected spanning ray graph. For every visibility above the benchmark the witness strictly separates also on an open neighborhood of the benchmark; use the same witness on both split flags. No optimality of the above examples among all five- or six-outcome frames follows.

## Complete one-fixed-label cyclic families

Assume a unitary implements a single m-cycle of regular labels and fixes the remaining label, with m=n−1. Both the regular-label trace and the fixed-label trace may vary. Let x be the nonnegative square root of one minus the fixed-label trace. In a common basis the regular frame vectors and the fixed effect are

    g_j=(x,ω^(a₂j),…,ω^(a_d j))/√m,  j=0,…,m−1,
    E_fixed=(1−x²)|0><0|,  ω=exp(2πi/m).

Here 0,a₂,…,a_d are distinct residues modulo m. To prove exhaustiveness, choose column phases along the orbit. U^m fixes its initial ray projectively, so after a scalar phase adjustment it is the identity on the orbit span. A single cyclic vector generates at most one dimension per eigenspace. When 0<x<1 its span is the whole space since its frame operator is I−E_fixed, which is invertible. The fixed ray is then one character line. Shift it to character zero and use the normalization equation separately on each eigenspace to obtain the displayed entries, with residual phases removed. At x=0 the span is the orthogonal hyperplane to the fixed ray. Any unused character can be assigned to the independent fixed line before shifting characters. At x=1 the regular orbit spans and any one of its character lines can be used as the distinguished coordinate. Automorphisms of the label cycle identify character sets under multiplication by any invertible residue. The checker enumerates all remaining sets. This gives two charts each for (3,5) and (3,6), and one for (4,6). General interior frames here need not be block diagonal.

**Node simulation.** At x=j/32 the embedded integer arrays give proposed bases V and stochastic responses. Each V/10⁹ has Gram error below 10⁻⁸ in Frobenius norm, implying that its exact polar unitary differs in operator norm by at most 10⁻⁸. Its column projectors differ by at most 3·10⁻⁸. Each stochastic row is clamped nonnegative and normalized, and the template masses from the first rows are normalized as well. At x=1 all flag responses transfer to regular label zero. Twirl the labeled simulations over the m rotations. The regular representative is the sum of each coefficient for label a times U^(−a)P_column U^a/m. Pointwise roots of unity are exactly representable at order four; at order five their cosines (√5−1)/4 and −(√5+1)/4 and the sine signs determine the roots. Integer squaring bounds their component errors. Quantized coefficients are floored at scale 10¹⁴. The checker bounds the operator error e from the nominal exact depolarized regular effect by symmetric absolute row sums and the explicit rounding budgets. By covariance each useful effect has that bound and the flag has bound me by normalization. At x=1 the latter is exactly zero.

For a nominal w and trace-relative effect error R the attained visibility is at least w/[1+d(2d−1)R]. To see this, retain a weight λ of the exact basis simulation and apply D_(1/d)⁻¹ to the residual target at visibility λw. Its central scalar is (1−λ)tr(E_i)/d, and the perturbation is at most λ(2d−1)R tr(E_i). The remaining effects are positive and sum to (1−λ)I. Every POVM is simulable at u=1/d: sample its rank-one refinement c_i P_i with probability c_i/d, test P_i, retain label i on success, and on failure draw a fresh independent label with the same distribution. Merge the refinement. This makes the new certificate independently replayable.

**Between nodes.** For x in [a,b], take the two-point vertex random variable with mean x and variance s=(x−a)(b−x). Writing S=|0><0|, the mean useful effect is E_i+sS/m, and the mean fixed effect is E_f−sS. At w equal to the lesser endpoint visibility, mix the endpoint simulators and retain a fraction v/w. For a difference J=mean E−E, the inverse-D_(1/d) residual is

    (1−v/w)tr(E)I/d − B J + A tr(J)I/d,   B=dv, A=B−v/w.

For useful labels it suffices that (1−v/w)(d−1+a²)/d > B(b−a)²/4. For the fixed label it suffices that (1−v/w)(1−x²)≥As. The checker uses either s≤(b−a)²/4 or s≤(b−a)(1−x). This closes the entire last interval even though the fixed trace vanishes at its endpoint. The inequalities cover the continuous families at the three visibilities in the table.

The general rank-two complement still permits arbitrary weighted Bloch configurations Σp_i b_i=0, including geometries with no unitary label cycle. Those configurations remain outside this exhaustive cover. The repeated-flag tetrahedral examples also show that a proposed unrestricted lower bound of 0.80 in the ququart six-label stratum, or of 0.80 in either qutrit stratum, would be false.

## Explicit irreducible configurations near the upper benchmarks

One can replace the density argument by finite examples with a certified upper bound of 0.798453 for both qutrit counts and 0.785584 for the ququart count. Orient the tetrahedron so its north effect has frame vector |0>/√2, and the other three vectors are |0>/√6 + ω^j |1>/√3, with ω a primitive cube root. For the unsplit benchmarks rotate the north row successively against each of the ℓ flag rows, keeping all other rows. Use the real Givens cosine (1−s²)/(1+s²) and sine 2s/(1+s²), s=10⁻¹⁰. These row rotations preserve tightness. All altered rows have nonzero |0> coefficient, so their overlap with each unaltered tetrahedral vector is nonzero. For independence, the ℓ+1 altered vectors are linearly independent in the span of north and flags, by invertibility of the rotation there, hence their projectors are independent. The linear span of the three unaltered effects meets operators supported on north and flags only at zero. Indeed their equatorial off-diagonal components can cancel only with three equal coefficients, and the remaining |1><1| entry then forces that common coefficient to vanish. This proves irreducibility and extremality.

For six qutrit outcomes split the original flag row into (3/5)|f> and (4/5)|f>, then rotate only the north and first flag rows by the same Givens rotation. The unrotated second flag has nonzero overlap with the mixed rows, and the remaining graph is connected. The three special rows determine distinct real lines in the north–flag plane. Their rank-one effects are independent: their coefficients in the real-symmetric basis form a homogeneous quadratic Vandermonde matrix with determinant proportional to the product of pairwise two-dimensional determinants. The same three unaltered effects complete an independent set.

Each Givens rotation is at operator distance at most 2s from I. Each moved frame row therefore changes by at most 2ℓs, and its rank-one effect by at most 4ℓs in trace norm. The supporting witness vanishes on all flag labels and has norm at most one on the useful labels. Only the north useful label moves. Depolarization contracts trace norm on Hermitians, so the score changes by at most 4ℓs. The strict margin at the stated rational test visibility exceeds this perturbation budget by exact arithmetic. These are explicit hard instances, with no assertion that any one is a global minimizer.
