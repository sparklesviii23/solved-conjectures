# An exact spectral reformulation and a ququart benchmark

Let W be an arbitrary finite tuple of Hermitian d×d witnesses. Adding a common scalar identity makes every W_i positive semidefinite and adds the same constant to both support scores. Define
\[
 K(W)=\{W_i^{1/2}bb^*W_i^{1/2}: \|b\|=1\},\qquad F(X)=(\operatorname{tr}\sqrt X)^2.
\]
The union over all labels i is understood, and conv_m permits at most m atoms. Then
\[
 h_{\rm proj}(W)=\max_{X\in\operatorname{conv}_d K(W)}F(X),\qquad
 h_{\rm povm}(W)=\max_{X\in\operatorname{conv}K(W)}F(X).
\]
Both hold for singular W and permit repeated labels. Thus the sharp all-POVM conjecture is exactly the assertion that the second maximum for the depolarized tuple never exceeds the first maximum for the original tuple, at the stated algebraic threshold. This is a sparsification problem with the input transformation fixed by the depolarizing channel.

For the first identity, fix an assignment i(r) of labels to d columns. Its score is the maximum over unit b_r of Σ_r |u_r*W_i(r)^{1/2}b_r|². Taking the square root, use Euclidean duality to introduce nonnegative coefficients √p_r with Σp_r=1, absorbing phases into b_r. The maximum over the orthonormal basis is then the nuclear norm of the matrix with columns √p_r W_i(r)^{1/2}b_r, by the singular-value decomposition. Squaring gives F of the desired convex combination.

For the second identity any POVM refines into finitely many vectors f_r satisfying Σ f_r f_r*=I. In the first argument replace the unitary by the d-by-m matrix with columns f_r. Its rows are orthonormal, so the same rectangular polar maximization gives the nuclear norm when m≥d. Conversely every such row isometry gives a POVM. Pad with zero probabilities if fewer than d atoms occur. Every convex combination is finite, and compactness gives attainment.

## A ququart roof with a strictly loose rank-pattern bound

Take tetrahedral qubit projectors P_i, four labels, witnesses W_i=P_i⊗I₂ and effects E_i=W_i/2. Their exact projective roof is 2+√3, and the depolarized E has exact projective-simulation threshold √3/2. The relaxed four-slot unit-trace SDP has roof 4 since its feasible effects E_i attain 4. This example isolates the effect of allowing more than four atoms.

The nonzero maximizing candidates in the first identity may take their atoms to be unit product vectors ψ_i⊗b with b a unit ancilla qubit. Normalizing any shorter atom increases its positive matrix, and F is monotone. For a four-atom mixture ρ with weights p_r and ancilla states B_r=b_rb_r*, tetrahedral squared overlaps are at least 1/3 for every pair including repeats. Therefore
\[
 \operatorname{tr}\rho^2\ge (2/3)\sum p_r^2+(1/3)\operatorname{tr}(\sum p_rB_r)^2\ge 1/3 .
\]
Put M=λ_max(ρ). For M≥1/2, trace Cauchy–Schwarz gives tr√ρ≤√M+√(3(1−M))≤√(1/2)+√(3/2). For M≤1/2 set a=1/6 and b=1/2. The quadratic interpolating √x at a with its derivative, and at b, majorizes √x on [0,b]. For an algebraic check rescale the eigenvalues by six, set y=t², and take q(y)=1+(y−1)/2+k(y−1)² with k=(√3−2)/4. Then q(t²)−t=(t−1)²[1/2+k(t+1)²]. The bracket decreases to zero at t=√3 and is nonnegative throughout the required interval. Its quadratic coefficient is negative by strict concavity. Summing this polynomial over the eigenvalues thus gives at most its sum on (b,a,a,a), whose second moment is 1/3. Squaring gives the roof upper bound.

For equality choose one atom ψ_i⊗conj(ψ_i) per label with equal probabilities. Their column Gram has diagonal 1 and off-diagonal 1/3, hence unweighted eigenvalues 2,2/3,2/3,2/3. Their polar basis attains the bound. Twirl its labeled measurements by the tetrahedral rotation group on the system and an independent ancilla depolarizing twirl. Each output has unit trace and lies in span(I,P_i⊗I), with identical coefficients across labels. This follows from the nontrivial order-three stabilizer of a tetrahedral vertex. Its witness score 2+√3 determines the twirled tuple as D_{√3/2}(E), since the target score is 2+2v. Larger v violates this witness. This is a four-outcome measurement on four dimensions. A tetrahedron in each of two direct-sum blocks with separately observed labels has eight outcomes and a different threshold.

## Alternative exact d=4 roof using complementary planes

For a rank-two plane P define
\[
 g(P)=\max_{i,j}\frac{\operatorname{tr}P(W_i+W_j)+\sqrt{(\operatorname{tr}PD)^2-4\det(D|_P)}}2,\quad D=W_i-W_j .
\]
Here D|_P denotes compression. The two-column maximum is obtained by diagonalizing this compression. A full basis is precisely a choice of two such bases on complementary planes, giving h_proj(W)=max_P [g(P)+g(I−P)]. Pairs may repeat labels. There are O(n²) comparisons at any fixed plane.

Write z for the unit two-vector of P and z' for the conjugate Hodge dual of z. Then tr(PD)=z* dΓ(D) z, where dΓ acts additively on the two exterior slots. The compressed determinant equals z*(Λ²D)z by Cauchy–Binet. Checking the bound B on a given pair of pairs reduces to L≥0, L²−a−b≥0 and (L²−a−b)²−4ab≥0, where a,b are the two nonnegative squared spreads and L is 2B minus the two pair sum traces. These are Hermitian polynomials of bidegree at most (4,4) after homogenizing; z lies on z∧z=0. The remaining task is a global polynomial inequality on the Grassmannian. No complexity or sharp positivity theorem for arbitrary tuples follows from this reduction.
