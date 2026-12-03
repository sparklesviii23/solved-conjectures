# Hesse extremality on the entire Weyl–Heisenberg family

For every qutrit unit vector φ, the nine labeled effects D_j|φ><φ|D_j*/3 are projectively simulable at t₃=(1+4cos(π/9))/6. Their orthogonal-flag extension to dimension four is simulable at the exact flagged Hesse threshold t₄ of Milestone 1. Equality in both problems is attained at φ=(0,1,−1)/√2. The result extends to mixed fiducial seeds by convexity. Uniqueness of the minimizing orbit is not required or asserted.

Run `python3 verify_global.pyz` with assertions enabled. The zipapp includes readable Python source in __main__.py and the integer proof data in cover.json. Unpacking the archive suffices to inspect both. The verifier enumerates the domain recursively from the root. The certificate consists of 31,804 labeled basis templates and 12,838 checked box-corner controls; it does not require trusting a solver or a prespecified list of regions said to be covered.

## Chart and symmetry

Use j=x+3z, D_j=X^x Z^z and the nine normalized Hesse rays h_j=D_j(0,1,−1)/√2. Their projectors have Hilbert–Schmidt Gram (3I+J)/4. Thus the map T(A)=Σ P_j tr(P_j A) has eigenvalue 3 on I and 3/4 on traceless matrices. For a pure ρ, p_j=tr(P_jρ) satisfy Σp_j=3 and Σp_j²=3/2. Some p_j≥1/2. Use a Weyl operation to make p₀ maximal, then remove the global phase and write the unnormalized vector as

    y(z)=(2(a+ib), 1+c+id, −1+c+id),     z=(a,b,c,d).

The overlap with h₀ is now √2. The nearest-ray condition implies 2(a²+b²)+c²+d²≤1. The original nine unnormalized squared overlaps are bounded above by the zeroth one. The verifier uses the equivalent bound |(√2 h_j)*y|²≤4.

The Clifford permutations on the nine rays are affine with determinant-one linear part over F₃ (shift, phase, Fourier and diagonal shear generators as in Milestone 1). Conjugation adds determinant −1. The stabilizer of the zeroth label therefore acts as GL(2,3), of order 48. In this affine chart every stabilizer acts real-linearly on z because it preserves the line h₀ and its perpendicular complement. Let l_j(z) be the linear part at zero of |(√2 h_j)*y(z)|². With c_j=(0,3,1,−2,7,−4,5,−3,8), choose the representative maximizing Σ c_j l_j over the stabilizer. The explicit cone inequalities are Σ c_j(l_j−l_{g(j)})≥0 for all 48 g. Together with the nearest-ray inequalities and ellipsoid these give a compact fundamental region, with ties on its boundary. This accounts for all 432 extended Clifford actions; no continuity of a sorting rule is needed.

## The same eight output coordinates in both dimensions

A triple of distinct labels j₁,j₂,j₃ and two qutrit unitaries L,R specify columns with qutrit block C=L diag(1,1,s) R. Take s=1 in dimension three. For the flagged measurement take s=u from Milestone 1, u²=(1+3t₄)/4, add flag row sqrt(1−u²)e₃*R, complete the basis with the flag label, and average the two flag signs. In both dimensions twirl the labeled strategy under the nine Weyl translations, preserving its reported labels by the corresponding permutations. Its augmented, trace-one qutrit seed is
[
 Y_s={1\over3}\sum_{k=1}^3D_{j_k}^*C_k C_k^* D_{j_k}+{1-s^2\over9}I .
]
For s=1 this is just three times the zeroth effect. For s=u the added scalar accounts for the known missing qutrit trace. The flag population in the three SIC-labeled columns sums to 1−u², independent of template; the flag effect is fixed by normalization. The flagged target is therefore met if the augmented seed equals I/3+t₄(ρ−I/3). The unflagged target uses t₃ in the identical formula. Let K_s denote the full convex region of simulable augmented seeds with these fixed scalar block data, allowing other simulations besides these templates.

K_s contains the trace-one Frobenius ball of radius 1/10 around I/3. For the unflagged case use the universal qutrit lower bound v₃>0.65: I/3+D with ||D||≤0.1 is the depolarization of the positive state I/3+D/v₃. For the flagged case simulate the qutrit block conditionally with probability (3+t₄)/4 and reserve the remaining qutrit probability for the flag. The required conditional seed is I/3+4D/(3+t₄). It also belongs to the preceding simulable qutrit ball argument, since 0.4/[(3+t₄)v₃]<1/3. Output the specified classical probabilities on the flag line. This use of the universal bound is independent of the WH theorem.

## Exact local patches near the critical fiducials

Use χ=(0,1,−exp(iθ))/√2 with θ=0 or ±2π/9 and their Clifford images. The latter phases are obtained from Hesse by a common diagonal unitary and independent shifts of z within the three rows: the prescribed cyclic phase differences can sum to zero after adding multiples of 2π/3. Hence all Gram determinants of triples are still 0 or 3/8. For each of the 24 independent triples containing label zero take the polar-shrunk seed as in Milestone 1, using eigenprojectors of the triple Gram at d²,m²,h². Weyl translation averaging of the original 72 equal-weight triple mixture gives exactly the equal-weight mixture of these 24 twirled seeds (count the three occurrences in each triple). Unitary conjugation and label permutations transport the Hesse simulation. All these seeds have the same score against |χ><χ|, namely (1+2t)/3 for t=t₃ or t₄. In particular their convex hull lies in a seven-dimensional affine plane.

In real Frobenius-orthonormal Hermitian coordinates form the nine-row matrix A of centered seed columns plus two additional columns I and |χ><χ|. The latter are perpendicular to the centered columns. Integer Schur elimination and interval rounding give smallest singular value >0.069. The verifier also inverts the quantized nine-by-nine Gram exactly; every row of the true weight right inverse restricted to the tangent plane has norm <4.1. Specifically solve the normal-augmented Gram against each centered column. The quantized solutions have squared norm <16, and the norm of the residual after transfer to the true Gram is bounded by the explicit perturbation estimate in the script. The weight increments sum to zero because the columns were centered.

For ε=||ρ−|χ><χ|||_F, the loss of the target score is tε²/2. Remove weight η=3ε²/4 of I/3 to restore the supporting plane. The remaining tangent displacement has norm at most (0.8ε+2ε²)/(1−ε²) since t<0.8. For ε<0.012 each weight increment has magnitude <1/24. This gives an explicit local radius in both dimensions, using only weights and the scalar interior seed. The supplied verifier also independently checks the smaller unflagged radius using a seven-coordinate extraction.

## Finite cover outside those patches

Start from [−1,1]⁴. On an axis-aligned box of side H, with corners b, multilinear weights λ_b satisfy
[
 \sum_b\lambda_b y(b)y(b)^* = y(z)y(z)^* +
 \sum_{k=1}^4 \operatorname{Var}(b_k) d_k d_k^* ,
]
where d_k are the four constant derivatives of y. Every variance is between 0 and H²/4. Set N₀=H²Σ d_kd_k*/4. At each corner the certificate exhibits realizations of the depolarized normalized matrix
[
 A_b=(y(b)y(b)^*-N₀)/\operatorname{tr}(y(b)y(b)^*-N₀)
]
in both seed regions, and checks the denominator is positive. A_b itself may be indefinite. Multiplying by the trace and summing the corner identities leaves a missing positive combination of the d_kd_k*. Their normalized states are the computational basis line or (0,1,1)/√2. The former generates a postprocessed basis measurement, also projective with the flag. The latter belongs to the phased WH SIC construction already certified in Global-frontier.md. Add these strategies in the missing proportions and divide by tr(yy*). Linearity of the depolarization gives exact inclusion at every point of the box. This interpolation is why a finite number of numerical samples alone would not give the theorem.

For a corner the integer data specify positive masses and a rational extrapolation m>t. Their normalized template combination approximates I/3+m(A_b−I/3). The verifier checks the Frobenius error is <(m−t)/(10t), including the template error. Mix the combination with weight t/m and a correcting seed from the radius-1/10 ball with weight 1−t/m. This gives the exact desired target. The rational extrapolation and integer masses are checked directly; their numerical proposal method is immaterial.

Each proposed L,R is a Gaussian-integer matrix divided by 10¹⁰. The verifier checks ||LL*−I||_F and ||RR*−I||_F are <10⁻⁹ by integer arithmetic. Take the polar factors as the actual unitaries. Their operator distances from the rational proposals are <10⁻⁹ by the singular value formula |σ−1|=|σ²−1|/(σ+1). Consequently each unitary-product column changes by <2.01·10⁻⁹ in norm, and its outer product by <4.1·10⁻⁹ in Frobenius norm. The script evaluates the augmented seeds with exact Gaussian-integer products, using u and the Weyl phases rounded within 2·10⁻¹⁵, and final coordinates rounded down to units of 10⁻¹¹. The total per-seed error is <5·10⁻⁹, as allowed in every corner test. Thus the certificate actually specifies exact projective strategies with rigorous enclosures.

The tree may also stop on a box excluded by the ellipsoid, one of the stabilizer walls, or a nearest-ray constraint. These are strict lower or upper bounds over the entire box. In geometry() the wall and overlap coefficients are rounded with error <2·10⁻⁸ per real coefficient; the integer tests include this slack. Finally boxes within a critical patch are checked from the Clifford word for χ. The normalized projector chart has Frobenius Lipschitz constant 2: ||y||≥√2, the operator norm of the real-linear chart derivative is 2, and the differential of the line projector has norm at most √2||dy||/||y||. The half-diagonal of a four-dimensional box is H. Hence twice the distance from its midpoint to the critical chart point plus 2H suffices.

The root traversal checks all 16 children whenever it cannot stop, and fails if it reaches the integer lattice limit without a proof. It returns 8,537 excluded leaves, 477 local leaves and 4,577 interpolated leaves. Every WH seed is covered. The Hesse ceilings from the threshold certificate and the qutrit polar ceiling give equality for the minima, respectively t₄ and t₃. The verifier does not use or assume a classification of all extremizers.
