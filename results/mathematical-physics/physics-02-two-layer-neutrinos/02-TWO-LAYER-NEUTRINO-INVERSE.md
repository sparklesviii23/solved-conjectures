# Exact two-layer neutrino survival tomography (two-flavor model)

**Claim.** Fix total baseline L>0, known nonzero vacuum splitting, and known mixing angle with s=sin(2theta)!=0 and c=cos(2theta)!=0. An unknown two-layer ordinary matter profile has positive lengths l1,l2, sum L, and nonnegative potentials v1,v2. Exact electron-neutrino survival probability on any open energy interval recovers the profile up to order reversal. If the two potentials agree, the artificial interface is not observable. Antineutrino survival adds no exact identifiability in this idealized model. A three-flavor extension under explicit nondegeneracy conditions is given below; neither result is a noisy inverse.

Normalize the traceless flavor Hamiltonian to H_i(z)=z s sigma_x+(v_i-z c)sigma_z in layer i, with z>0 proportional to inverse energy. For real z, let omega_i=sqrt(z²-2c v_i z+v_i²), alpha_i=l_i omega_i and n_ix=z s/omega_i. Put U=exp(-i l2 H2) exp(-i l1 H1). Its transition probability P=1-P_ee equals X_x²+X_y² when U=X_0 I-i sum X_i sigma_i; the coefficients are real. Direct multiplication:
    X_x=n_1x sin(alpha_1) cos(alpha_2)+n_2x cos(alpha_1) sin(alpha_2),
    X_y²=[s z(v2-v1)/(omega1 omega2)]² sin²(alpha_1) sin²(alpha_2).
In particular X_y=O(1/z). Each entry of U is entire in z. The probability on the real line is the restriction of the entire function obtained by replacing the complex-conjugate factor with conjugated Taylor coefficients. Hence data on any real open interval suffice for uniqueness of the analytically continued real spectrum. This is an exact-data reasoning tool, not a stability guarantee.

Write M_1=l1 v1+l2 v2, M_2=l1 v1²+l2 v2², S=v1+v2, D=v1-v2, phi_i=l_i(z-c v_i), phi=phi1+phi2=zL-c M_1. Using omega_i=z-c v_i+s² v_i²/(2z)+O(z^-2) and n_ix=s(1+c v_i/z+O(z^-2)), obtain
    P/s² = sin²(phi) + G(z)/z + O(z^-2),
    G(z) = (s² M_2/2) sin(2phi) + c S sin²(phi)
           + (c D/2) [cos(2phi2)-cos(2phi1)].
Indeed X_x/s=sin(alpha1+alpha2)+(c/z)[v1 sin(alpha1)cos(alpha2)+v2 cos(alpha1)sin(alpha2)]+O(z^-2). The bracket equals [S sin(alpha1+alpha2)+D sin(alpha1-alpha2)]/2, and the mixed product gives [cos(2alpha2)-cos(2alpha1)]/2. Expanding alpha1+alpha2 then gives G above.

The leading trig polynomial sin²(phi) identifies phi's phase modulo pi (which is all that G needs). An error tending to zero at infinity cannot disguise a nonzero finite trig polynomial: average the difference after multiplying by each inverse-frequency exponential over [T,2T] as T->infinity. Apply the same operation to z(P/s²-sin²(phi)) to recover G. The constant Fourier coefficient of G is c S/2. Its sine coefficient at known phase 2phi is s² M_2/2, because the interior frequencies 2l_i are strictly less than 2L. Thus S and M_2 are determined.

If v1!=v2 and l1!=l2, the two distinct interior frequencies are both nonzero in G, each with absolute positive-frequency coefficient |cD|/4. They determine the unordered lengths and the absolute density difference. Together with S this gives the unordered potentials. The two possible assignments give different M_2, by (l1-l2)(v1²-v2²)!=0 for distinct nonnegative potentials, so the pairing is unique. Orientation is the only remaining symmetry.

If there are not two distinct interior frequencies, then the profile is constant or has equal layer lengths. (Two equal-length terms can cancel; do not use their absence alone as a constant-profile test.) In either case M_2/L-S²/4=(v1-v2)²/4. Zero means a constant profile of potential S/2; otherwise both lengths are L/2 and the unordered potentials follow from S and this difference. These cases handle cancellation of phase-shifted interior frequencies without a genericity assumption.

Reversing layer order transposes U because the layer matrices are symmetric, and in particular preserves its diagonal survival amplitude. Changing all potentials to their negatives at z is equivalent to negating the Hamiltonians at -z. Because the matrices are real, this conjugates the propagator at -z and preserves the probability. The antineutrino spectrum on positive z is therefore already fixed by the entire neutrino probability. No claim about analytic continuation with finite experimental error is made.

Context: Akhmedov, Tortola and Valle, https://arxiv.org/abs/hep-ph/0502154, study neutrino geotomography using different source and detection probabilities; Akhmedov et al., https://arxiv.org/abs/hep-ph/0105029, discuss reversal/T effects. No priority claim for the precise inverse above.

## Three flavors under explicit nondegeneracy conditions

In the mass basis write H_i(z)=z diag(lambda_1,lambda_2,lambda_3)+v_i w w^T. Remove arbitrary electron-row phases by rephasing the mass eigenvectors so w is real and nonnegative. Assume lambda_1<lambda_2<lambda_3, the adjacent gaps are different, all u_j=w_j²>0, sum u_j=1, and T_3+T_1!=0, where
    T_i=sum_(j!=i) u_j/(lambda_i-lambda_j),   nu_i=u_i T_i.
These conditions are on the known vacuum parameters. The claim is the same as in the two-flavor case: exact electron survival over any open interval determines both layers up to reversal, and constant profiles have no identifiable interface. The proof here does not cover exceptional vacuum parameters failing these hypotheses.

The propagator amplitude A_ee is analytic. For large positive z use ordinary nondegenerate perturbation of the simple eigenpairs of diag(lambda)+v_i w w^T/z. Its eigenvalues for H_i are
    z lambda_j + v_i u_j + v_i² nu_j/z + O(z^-2).
The corresponding eigenvector is e_j+(v_i/z) sum_(k!=j) w_j w_k/(lambda_j-lambda_k) e_k+O(z^-2). These follow by substituting the expansions into the normalized eigenvalue equation order by order. The overlap with w is w_j(1+v_i T_j/z)+O(z^-2). Let M_1,M_2,S,D retain the definitions above. The amplitude expansion is A=A_0+A_1/z+O(z^-2) with
    A_0 = sum_i u_i exp[-i (z lambda_i L + u_i M_1)],
    A_1 = sum_i u_i [S T_i-i nu_i M_2] exp[-i (z lambda_i L+u_i M_1)]
         + D sum_(i!=j) u_i u_j/(lambda_i-lambda_j)
              exp[-i (z(lambda_i l1+lambda_j l2)+u_i v1 l1+u_j v2 l2)].
For the second sum, the first-order overlap between eigenvectors i in the first layer and j in the second is D w_i w_j/[z(lambda_i-lambda_j)]. This accounts for an internal change of mass-eigenstate label. The probability's leading and first-order trigonometric polynomials are |A_0|² and A_1 conjugate(A_0)+A_0 conjugate(A_1), respectively, and are determined by the spectrum as before.

At the largest positive frequency F=(lambda_3-lambda_1)L, use the convention coefficient of exp(-i z F). The leading coefficient is u_3 u_1 exp[-i(u_3-u_1)M_1], nonzero. The first-order coefficient at F divided by that leading one is
    S(T_3+T_1)-i (nu_3-nu_1) M_2.
Indeed every mixed-path frequency in A_1 is strictly inside (lambda_1 L,lambda_3 L), and so cannot reach F after multiplication by conjugate(A_0). Since nu_3>0>nu_1 and T_3+T_1!=0, the complex ratio determines S and M_2 without unwrapping M_1.

Let g=min(lambda_2-lambda_1,lambda_3-lambda_2). If l1!=l2 and D!=0 then the largest mixed absolute frequency in the first-order probability is
    F_mix=F-g min(l1,l2)> F-g L/2.
It is attained by the unique triple (i,j,k) with i!=j, assigning the shorter segment to the near-extremal eigenvalue and the longer segment to the corresponding extreme, and multiplying by the leading term of the opposite extreme. More explicitly the nearest mixed path to lambda_3 L uses eigenvalues 3 on the longer segment and 2 on the shorter, and the nearest mixed path to lambda_1 L uses 1 on the longer and 2 on the shorter. Their deficits are the two distinct adjacent gaps times the shorter length, so just one is at F_mix. At this frequency no other first-order terms can cancel it: differences with a non-extreme leading term have a larger deficit, and the largest non-top purely diagonal frequency is F-gL. The magnitude of the coefficient is |D| u_i u_j u_k/|lambda_i-lambda_j|. Hence F_mix determines the lengths and the coefficient magnitude determines |D|. Combine these with S and M_2 to recover the pairing uniquely for distinct nonnegative potentials, as above.

If no first-order frequency lies strictly between F-gL/2 and F, the layers have equal lengths or equal potentials. Equal lengths have no mixed frequency above that threshold even if the boundary frequency cancels. S and M_2 recover the constant profile or the equal-length profile by the same identity as above. Symmetry under reversal and the exact neutrino/antineutrino relation follow as in the two-state argument, in this real rephased electron-survival representation. No assumptions about experimental access to arbitrarily low energies are used beyond analytic identity from exact continuous data; stable continuation is not asserted.
