# A ten-outcome neighborhood at the exact flagged-Hesse threshold

**Theorem.** For every normalized ten-outcome POVM E on C⁴ with tuple Frobenius distance from H less than 10⁻⁶⁰, D_v(E) is projectively simulable at the exact visibility v of Milestone 1. The same statement holds around any common unitary rotation of H. The radius is conservative. The standard-library verifier verify_ridge.py includes the threshold arithmetic and the finite matrix certificates. Run with Python 3, assertions enabled.

## Endpoints, trace, and score

Use the Milestone 1 notation d,m,h for the increasing positive roots of 8x⁶−24x⁴+18x²−3, u=(h+m)/(3−d), v=(4u²−1)/3, and K=d+(3−d)u². The supported target score for W_i=P_i+bI+dF and W_f=0 is K+3b. Put
[
 a=(1+sqrt{(3+sqrt3)/2}+sqrt{(3-sqrt3)/2})/2,quad
 b_- = 1+sqrt3/2-K,qquad b_+=K-d-a^2.
]
At the lower endpoint take two distinct SIC rays as columns of A, use the polar columns A(A*A)^(-1/2) in the qutrit subspace, and assign their two-dimensional orthogonal complement to the flag. Its score is 2b+1+√3/2. At the upper endpoint use A with ray labels (0,1,3,4) in the threshold indexing. Use (AA*)^(-1/2)A as the qutrit rows and a unit row from the right nullspace (conjugate transpose of a null vector) as flag row. Label all four columns by their SICs. The eigenvalues of AA* are 1,(3±√3)/2 by direct multiplication. The four diagonal entries of sqrt(A*A) are equal by the cyclic symmetry of the affine square. Thus the score is 4b+d+a². The fixed-pattern polar bound and concavity from Milestone 1 give optimality within both classes. Every other class besides the independent triple is strictly below at both endpoints by the certificate, shifting the midpoint bounds by n times the change in b. The independent-triple upper bound is K+3b identically. The opposite endpoint competitor is strictly below because its slope differs. Linearity certifies the entire interval, and the displayed strategies violate the bound immediately outside.

Let X₀=D_v(H). For either endpoint write c=(1−v)(1+4b+d)/4, q=v(1+b)+c. For the depolarized witness the dual matrix q(I−F) has slack with eigenvalues (0,v,v,−v(b+d)−c) for each SIC, and (q,q,q,0) for the flag. All positive eigenvalues exceed 1/10. Write K_a for the ten original line projectors, t_a for their ideal weights, and l_a=tr((I−K_a)E_a). The loss L=〈W,X₀−D_v(E)〉 is the sum of the ten positive slack pairings, hence Σl_a≤10L. Block positivity gives ||E_a−K_a E_a K_a||²_F≤3l_a. By normalization and the lower Gram eigenvalue 3/4 of the ten projectors, the squared sum of on-line coefficient errors is ≤(40/3) times the squared sum of these remainders. The two pieces are orthogonal. Therefore **both endpoint losses are ≥||E−H||²_F/430**.

First rotate E to minimize its Frobenius distance to H. Stationarity gives Σ[H_a,E_a]=0 and the distance does not increase. Rotate back after simulation. In the rest of the proof E denotes this representative. If L=0 then E=H. Write δ=tr E_f−1, η=|δ|. Choose the lower endpoint and the two-flag strategy for δ≥0, the upper endpoint and the zero-flag strategy otherwise. Since δ=l_f−Σ_i tr(F E_i), η≤10L. For M the selected strategy,
[
 widetilde X=(D_v(E)-eta M)/(1-eta)
]
is normalized and has flag trace one exactly. Its loss relative to the selected endpoint is L/(1−η). Only this algebraic subtraction is used here. Feasibility of the residual follows from the construction below.

## The simulation coordinates and the exact differential

Use each of the 72 independent triples once with each flag sign, for 144 equal weights. With ray matrix A, let Π_s be the spectral projectors of A*A at s², s=d,m,h. The qutrit columns are A(uΠ_d/d+Π_m/m+Π_h/h), and the flag row is ±sqrt(3(1−u²)) times the first row of Π_d. The diagonal of Π_d is 1/3. Normalize the basis by completing with the complementary flag-labeled projector. Averaging the signs removes cross blocks. The remaining blocks transform covariantly under the transitive Clifford triple action (spectral projectors transform under column permutations and phases). Thus the equal-weight average has the three Milestone 1 moments and equals X₀. This choice fixes the otherwise free flag phase for each pair.

Define P to retain 142 real coordinates of a normalized tuple difference. Omit the flag effect, pack each other Hermitian matrix by its four diagonal entries followed by real and imaginary parts of the six upper triangular entries in lexicographic order, then omit the first two diagonal entries of label zero. P contracts Frobenius norm. On the tangent subspace with flag trace zero and score zero it is invertible: on the two omitted coordinates the trace normal is (1,1) and the witness normal has entries differing by 1/2. This holds throughout the witness interval.

Use independent weight parameters projected orthogonally onto the sum-zero subspace and the 16 real anti-Hermitian generators per basis (iE_jj and for i<j the real skew and imaginary symmetric matrix units). The rotation derivative is the commutator divided by 144. Every column is tangent to the two exact constraints by trace invariance and stationarity of the attaining basis. The verifier proves that the retained-coordinate Gram exceeds (0.000999)² I. In particular rank is exactly 142 and the least nonzero singular value with the full output Frobenius norm is also ≥0.000999 in these parameter units.

Specifically all basis entries are enclosed by directed fixed-point interval arithmetic. Weight and rotation columns are rounded with error ≤2/S per entry, S=10¹³, before orthogonal weight centering. The Gram of the quantized columns minus 10⁻⁶ I passes positive Schur pivots. At each elimination step rounding the Schur complement costs at most its dimension in units of the last place in operator norm, which the code subtracts from the diagonal. The Jacobian operator error is bounded by its Frobenius error, <10⁻⁶. No floating-point spectral decisions enter.

## Comparing the two quadratic losses

Surjectivity alone gives no comparison between curvatures. Here is the additional finite matrix inequality used in the radius proof. All norms on real parameter vectors are Euclidean.

Use parameters z=(w,φ,r). Weights are 1/144+100 w_centered. On basis k apply first exp(A_k), with A_k=(12/√5)Σ_j r_kj G_j in the generators just specified, then the free flag phase exp(1200 i φ_k F). Denote the tuple map by Φ and its retained derivative by J. The quantized derivative J₀ uses exactly the previous rounded columns, with the same scaling. The full-rank estimate implies an actual right inverse R of J of norm ≤1002, since the weight and ordinary rotation scalings are ≥1 and the phase columns only add a positive Gram. Also ||J−J₀||<2·10⁻⁷ by the per-entry error, 2592 columns, and maximum scaling 1200 (weight centering contracts the error).

Write E_a−H_a=X_a+N_a where N_a=(I−K_a)E_a(I−K_a) and X_a consists of the scalar and the two off-diagonal blocks in the line/complement decomposition. Parametrize X by a real 70-vector y with one scalar and three complex off-line coefficients per label, in the orthonormal bases in the verifier. Write B y=P D_v(X), using the same extraction of SIC entries even before imposing normalization. Define C by
[
 y^T C y=sum_{a,j} c_{aj}|y_{aj}|^2+
 1000igl(|operatorname{pack}(sum X_a)|^2+
 |operatorname{pack}_{m skew}(sum[H_a,X_a])|^2igr).
]
The packings use real diagonal (imaginary for skew) and upper triangular real/imaginary parts. The scalar coefficient has cost zero. The SIC cross coefficients have costs 2,2,0.28 (two qutrit directions then flag), and the flag cross coefficients each cost 0.09. For distance <0.001 these costs are bounded by the corresponding endpoint slack eigenvalues divided by the on-line weight t_a+0.001. Block positivity gives xx*≤(t_a+0.001)N_a for the cross column x. Thus the first sum costs at most L. Normalization and rotation stationarity bound the two constraint norms by Σl_a and 2Σl_a. In particular yᵀCy≤L+500000 L².

The verifier proves the positive definite block inequality
[
 egin{pmatrix} J₀J₀^T & B\B^T & Cend{pmatrix}>0 .
]
The upper block is the integer Gram of the centered and scaled quantized columns. The other blocks use rational intervals. The 212-dimensional test subtracts the operator rounding error before positive Schur elimination. Taking the Schur complement gives a solution z₀ of J₀ z₀=B y with ||z₀||²≤yᵀCy (take the least-norm solution). The normal cost of ordinary rotations in these coordinates is small enough: the active-triple dual slacks on each column have norm ≤hu<1.4 and kill that column. Hence at each seed the score loss is at most 1.4||exp(A_k)−I||²_F≤1.4||A_k||²_F. Flag phases leave the witness unchanged. When each weight is ≤1.01/144 the weighted loss is at most 1.4·1.01·(2/5)||z||², using Frobenius orthogonality of the generators and their squared norms ≤2. This estimate applies to either endpoint.

## Quantitative lift and the normal coordinate

Let e<10⁻⁶⁰ be the centered distance. The endpoint tuple has Frobenius norm <10 (each SIC witness has eigenvalues 1+b,b,b,b+d), and depolarization contracts this norm. Thus L≤10e and sqrt(L)<10⁻²⁹. We have ||z₀||≤1.001 sqrt(L).

For 0≤t≤2L set X(t)=(tilde X−t D₀(H))/(1−t). Its flag trace is one. Uniformly,
[
 |P(X(t)-X₀)-By|le100 L .
]
Indeed ||D_v(N)||≤Σl_a≤10L, each original POVM tuple has norm ≤2, removing the endpoint mixture changes D_v(E) by at most 4η/(1−η), and the interior subtraction changes the residual by at most t(4+4η/(1−η))/(1−t).

On ||z||≤2sqrt(L) the weights lie in [0.99/144,1.01/144]. The retained map f(z)=P(Φ(z)−X₀) has second derivative norm ≤10⁸, Lipschitz with constant 10¹² there. For details, the derivative of an anti-Hermitian exponential in k directions is the symmetrized simplex integral with unitary factors, bounded by the product of the direction norms. Conjugation uses generators of norm at most twice the matrix generator norm. For each seed the sum of phase and ordinary scales in the generator norm is ≤1210 per unit direction (use ||Σr_jG_j||_F≤√2||r||). Thus the kth derivative of each conjugated tuple has norm ≤2·2420^k. The absolute sum of weight derivatives is ≤1200 per unit direction. The product rule gives precisely the second- and third-order bounds checked in the script.

At z₀ the retained residual has norm ≤(100+10⁸)L+2·10⁻⁷·1.001 sqrt(L), using Taylor's theorem. Lift with z=z₀+R a, or equivalently iterate z↦z+R(P(X(t)−X₀)−f(z)) on z₀+range R. On the ball of radius 0.002 sqrt(L) about z₀ in this affine space the contraction constant is ≤1002·10⁸·2sqrt(L)<1/2. The first step is ≤0.001 sqrt(L). Hence a solution z(t) exists, depends continuously on t by uniform contraction, and satisfies ||z(t)||≤1.01 sqrt(L).

The simulator (1−t)Φ(z(t))+t D₀(H) now agrees with tilde X in its 142 retained coordinates and flag trace. At t=0 its endpoint loss is <L by the rotation-cost estimate. At t=2L its loss is ≥2L·v(9−3d)/4>L/(1−η), since the interior strategy has loss v(9−3d)/4>1 and the deformed bases have nonnegative loss. (Here η<1/2.) Continuity gives exact equality of endpoint scores between these two values. Invertibility of the two omitted-coordinate equations now gives equality of every labeled effect. Mix back ηM and undo the centering rotation. This proves the theorem.

## Independent split labels

The theorem includes arbitrary ten-effect perturbations; effects may change rank. Stochastically splitting any of these ten effects by outcome-dependent scalar probabilities is also covered because the channel is linear. In particular every positive refinement of a rank-one coarse effect is of that form. A perturbed group of split effects can instead sum to a higher-rank coarse effect with nonproportional children, even if each child is rank one. Simulating the sum does not lift those children with the specified operators. The missing step is a labeled refinement of the simulation satisfying each child matrix equation, or a separate differential and normal-cost certificate on the enlarged outcome space. No radius for those independent splits follows from this proof.
