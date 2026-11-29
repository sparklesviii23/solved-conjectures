# Global separation of a mass fault and a spring fault using two in-gap peaks

## Theorem

Consider the calibrated fixed-end mechanical SSH chain of the companion note: an even number n=2m of equal nominal masses (scaled to 1), alternating weak and strong springs 0<a<b, with weak interior end bonds and strong wall springs. Exactly one component changes by a nonzero amount, retaining positive mass/stiffness. At each of the two distinct tracked central modes observe its squared frequency and its two calibrated endpoint modal residues. Assume both peaks lie in the clean open bulk gap (2a,2b). Then the data determine whether the fault is a mass or a spring, of arbitrary size and at arbitrary location, including wall springs. No extra static measurement is needed in this setting.

The theorem classifies the **type**, not necessarily the location among faults of the same type. Outside this measurement scope (one endpoint or a peak that has left the gap), the exact candidate test and static type discriminator of the companion note still apply as stated; no general peak-only uniqueness in those settings is claimed.

## 1. A common signature gives a common terminal transfer state

Let λ be a shared observed squared frequency of the same ordered index in two candidate models. Write K u=λ M u. The residue at endpoint i is u_i²/(uᵀ M u), the coefficient of (λ−z)⁻¹ in the diagonal of (K−z M)⁻¹. Thus the two residues give |u_n/u_1|. For positive springs and masses, the sign of u_n/u_1 is fixed by the ordered eigenvalue index, not the coefficients. One elementary proof uses the symmetric irreducible tridiagonal matrix A=M⁻¹ᐟ² K M⁻¹ᐟ² and interlacing for its first (n−1)-site principal minor. The eigenvector recurrence expresses u_n/u_1, up to a positive factor, as det(A_[1:n−1]−λI) since each off-diagonal entry is negative. Strict interlacing follows from the irreducible tridiagonal recurrence. Consequently, normalizing u_1=1, the two candidate modes have the same signed u_n.

Use displacement u and rightward spring force F=k(u_next−u), in the following elementary transfer steps (vectors ordered as (u,F)):
- across a spring of reciprocal stiffness r: S(r)(u,F)=(u+rF,F);
- across a mass m: M(m)(u,F)=(u,F−λmu).

The initial state is (1,k_left), and output just after the last mass is (u_n,−k_right u_n), using the nominal wall constants. A left or right wall spring change t is represented instead by adding t u to the force update at its endpoint mass, keeping both nominal wall constants for initialization and output. This representation follows either directly from the force balance or from the wall spring contribution t e_j e_jᵀ to K.

An interior spring fault changes one reciprocal spring strength, hence changes one transfer step by a shear whose image is the displacement axis. A mass fault changes one step by a shear whose image is the force axis. A wall spring fault, in the onsite representation, changes a step by a shear whose image is the force axis as well. The whole transfer's difference from the nominal transfer is the changed step times the nominal prefix and suffix, because each fault changes exactly one step. Consequently, equality of the terminal states forces the two defect increments, transported to a common step, to be collinear if neither increment is zero.

In the clean gap the only possible clean poles are the central pair, and neither can be a pole of any nonzero mass change: its eigenvector has no zero entries (apply lowest-eigenvector positivity to sign-conjugated TTᵀ and TᵀT as in the companion proof), and the rank-one determinant identity excludes retaining the clean pole. Thus any shared in-gap peak is off the clean spectrum. If one increment were zero, equality of outputs would make the nominal chain satisfy both wall conditions at λ. That is impossible off the clean spectrum. Therefore collinearity is necessary at both distinct shared peaks.

## 2. Interior spring: collinearity requires a mixed-boundary eigenvalue

Label spring k the bond joining sites k,k+1. Compare a mass fault at site j and an interior spring fault at bond k. Cancel the invertible common nominal suffix. If j≤k, transport the mass increment (u_j,F_j)=(0,1) at the step just after mass j through to the step after spring k. For collinearity with the displacement axis its force must be zero. This is exactly the eigenvalue condition for the alternating subchain on sites j+1,…,k, with fixed displacement at j, and zero external force at the right. If k=j the set is empty and the transported force stays 1, so collinearity is impossible.

If k<j, start the spring increment (u_{k+1},F_k)=(1,0) just after the spring, and transport to mass j. For collinearity its displacement must vanish. This is the free-left, fixed-right eigenvalue condition on sites k+1,…,j−1. Again an empty set gives no solution. These are boundary conditions on *nominal* subchains.

Any such nonempty alternating fixed/free subchain has **at most one eigenvalue in (2a,2b)**. Reflect it across the free end, inserting its missing alternating spring between the central reflected sites. In the reflection-even subspace those two sites have equal displacements, so the inserted spring has zero extension. The original mixed-boundary vibration problem is exactly this reflection-even restriction. The doubled fixed/fixed chain has diagonal d=a+b and an even number of sites with uniform masses. Its hopping block T is square bidiagonal with constant positive entries on each of the two diagonals. The matrix TᵀT is a tridiagonal Toeplitz matrix with diagonal a²+b² and absolute off-diagonal ab, minus a nonnegative rank-one correction at one endpoint. The Toeplitz matrix is bounded below by (b−a)²I, so at most one singular value is below b−a, by the min-max principle. The doubled chain thus has at most one gap pair d±σ. Its chiral sign matrix that alternates signs site by site swaps the pair and anticommutes with the reflection (the length is even). Because the eigenvalues are simple, the two modes have opposite reflection parities. At most one is in the reflection-even subspace. This proves the claim, which excludes two shared peaks.

## 3. Wall spring

By spatial reflection take the fault to be the left wall spring. If the mass fault is also at site 1, matching the increments requires t_spring=−λ t_mass. This cannot hold at two different frequencies for nonzero faults.

Otherwise take j>1. Both increments are now force-axis increments. Transport from site 1 to site j and require zero displacement there. This gives the nominal fixed/fixed chain on sites 2,…,j−1, with its left bounding spring weak. An empty subchain is impossible because the single spring transfers the force-axis increment to a nonzero displacement. For an even nonempty subchain, its first and last *interior* bonds are strong, and the hopping block is bI+aS with a shift S of norm ≤1. All singular values are ≥b−a, so it has no gap eigenvalue. For an odd subchain, the rectangular hopping block has one more row or column than the other; on the smaller sublattice its Gram matrix is Toeplitz with diagonal a²+b² and off-diagonal ab. Its nonzero singular values are therefore all ≥b−a. Only the unpaired central mode at d may be in the gap. This excludes two shared peaks at a wall fault too.

## Interpretation

Couplings with distinct types could agree on a given single mode only if an intervening nominal segment also resonates at that frequency (apart from the colocated wall/mass special case). The alternating chain places at most one such segment resonance in the entire gap. That is why two boundary signatures close the distinction nonperturbatively. The proof uses the peak locations and intensity *ratios* at the two ends; a common unknown positive gain for each mode cancels, provided the relative gain of the two sensors is calibrated.

Companion exact candidate test: 09-SSH-EXACT-PEAK-INVERSE.md. Mechanical SSH baseline: https://arxiv.org/abs/2611.14826 and https://arxiv.org/abs/2310.00547.
