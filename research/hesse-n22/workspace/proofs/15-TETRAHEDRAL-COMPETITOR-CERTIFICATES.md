# Flagged Hesse: exact visibility bracket and two competitor exclusions

The exact bracket for the critical visibility of the Hesse-plus-flag four-level measurement is
\[
 0.7823298\ \le v_*\ \le \frac{984293}{1258155}=0.782330475974741\ldots .
\]
The lower bound is the separate exact primal simulator. The upper bound below closes the comparison with both tetrahedral candidates: their certified visibility lower bounds, 0.7855227694 and 0.789, are strictly higher than the Hesse upper bound. Neither candidate can beat the flagged Hesse measurement. Its optimality over all four-level measurements is still open.

## Exact Hesse upper bound

Use the SIC unit-vector projectors P_i on the qutrit block, its identity projector P_q, and flag projector P_f. On SIC labels define W_i=P_i-(68/100)P_q-(19631/100000)P_f, and set W_f=0. This is a linear witness for all labeled projective measurements, including repeated labels on distinct basis columns. For each rank vector r, produce a Hermitian block-diagonal matrix Y and rational shifts t_i with
\[
Y+t_i I_4\succeq W_i \quad(r_i>0).
\]
Then for every labeled PVM of ranks r the score is at most Tr(Y)+sum_i r_i t_i, because its effects are positive and sum to the identity. By linearity the same cap applies to mixtures and stochastic relabeling. This is the rank-vector relaxation of [Cobucci et al.](https://arxiv.org/abs/2508.03652), used here only as a sufficient dual certificate.

Of the 715 rank vectors, there are 15 orbits under the Hesse symmetry. The exact verifier constructs the permutations directly from the shift, clock, discrete Fourier and phase unitaries, checks that each permutes the nine projectors, closes the 216-element label action, and checks full orbit coverage. For each representative it verifies positive definiteness of the dual slack matrices by exact leading principal minors on the qutrit block and a strict scalar flag inequality. Numerical generation is not part of the verification. The maximum of the 15 exact upper bounds is 549207/1000000.

For noisy flagged Hesse the witness score is T-aS-bL with S=(9+3v)/4, T=(3+9v)/4, L=3(1-v)/4, a=68/100, b=19631/100000. Equating this increasing affine score to the exact cap gives v=984293/1258155. In particular the complete proof of the competitor comparisons does not depend on the accuracy of any reported floating-point thresholds.

## User certificate: the eight-outcome direct sum

The supplied verifier was replayed unmodified. It checks that 576 specified conjugations are unitary, reconstructs three labeled bases from their exact Cayley seeds, twirls each over the 576 maps, and checks equality of all eight resulting 4x4 operators after taking positive algebraic barycentric weights. Whether those 576 chosen matrix representatives are literally closed under multiplication is not needed: averaging any finite collection of unitary conjugations with label permutations is a valid convex mixture of labeled PVMs. The verified operator identities use rational arithmetic over Q(i, sqrt(3)).

Two nontrivial seeds give a crossing at v_cross = 0.7855227694664..., in the exact interval (0.7855227694, 0.7855227696), as separately verified from the raw columns of the untwirled seeds using SymPy. Their coordinates are S = sum_a Tr(P_block(a) F_a), T = sum_a Tr(P_a F_a). Both are unchanged by every map in the twirl. The canonical twirled effect at a is alpha P_a+beta(P_block(a)-P_a)+gamma P_other(a), where alpha+beta+2 gamma=1/2, S=8(alpha+beta), T=8 alpha. The noisy direct sum has (S,T)=(2+2v,1+3v). Mixing the crossing with the constant-label twirl reaches v0. The published-looking decimal 0.78555 in the supplied note is not established as an optimal threshold by this certificate; 0.785522769... is a rigorous lower bound.

### Robust exclusion of nearby nonsymmetric candidates

For any d and m, write J for the uniform trivial m-outcome measurement, J_a=I_d/m. If D_a are Hermitian, sum_a D_a=0, and sum_{a<m} ||D_a||_op <= 1/m, then J+D is projectively simulable. For each a<m with r_a=||D_a||_op>0, mix with weight 2r_a a binary POVM on labels a and m whose effects are (I+D_a/r_a)/2, (I-D_a/r_a)/2. A binary POVM is projectively simulable: diagonalize its first effect, measure in that eigenbasis, and choose either reported label conditionally with the prescribed eigenvalue probability. Weighted binary components yield D_a on a, -D_a on m, and baseline r_a I each on a and m. Fill the remaining baselines with constant-label PVMs, with weights 1/m-r_a on a<m and 1/m-sum_{a<m}r_a on label m; these are all nonnegative and the total weight is one.

The noisy direct sum at v0 is the mixture (1-w) times the certified crossing plus w times J, with w=1-v0/v_cross. Thus any Hermitian tuple perturbation of its *depolarized effects* having zero sum and sum of the first seven norms at most w/8 remains simulable, including perturbations breaking every tetrahedral symmetry. The exact verifier guarantees w/8>0.000508; its decimal value is 0.0005080962625380. This is a sufficient radius in the specified norm, not an optimal one.

## New certificate: the sixteen-outcome tensor product

Let P_i for i=0,1,2,3 be the qubit rank-one projectors on the four Bloch directions (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1), divided by sqrt(3). The undepolarized product measurement is E_ij=P_i tensor P_j /4. Its noisy effects are v E_ij+(1-v)I_4/16.

Twirl a labeled basis over independent rotational tetrahedral symmetries on both qubits and qubit exchange, with the corresponding action on the outcome labels (i,j). This is a finite convex combination of projective measurements on the same four-dimensional space, even if orbit points repeat. The action is transitive on outcomes, so each twirled effect has trace 1/4. The stabilizer of an outcome includes a 120-degree rotation around P_i on the first qubit and a corresponding independent one around P_j on the second; commuting with both forces the effect to be diagonal in the product bases given by P_i,I-P_i and P_j,I-P_j. At (i,j)=(0,0), swapping the two qubits additionally equates the two middle diagonal entries; transitivity imposes the same equality at each outcome. Thus an effect is a combination of I_4, L_ij=P_i tensor I_2+I_2 tensor P_j, and T_ij=P_i tensor P_j, with common coefficients across the outcomes. These operators are linearly independent, so their trace pairings with the effect, and equivalently the trace and global scores L=sum_ij Tr(L_ij F_ij), T=sum_ij Tr(T_ij F_ij), uniquely determine the twirled effects. Scores can be calculated on untwirled seeds because each term is covariant and labels are permuted by the same group action.

For the noisy product (L,T)=(4+4v,1+3v), so the visibility line is 3L-4T-8=0. Two exact skew-Hermitian matrices K (integer real and imaginary parts divided by 100) and labels, all in the verifier, produce orthonormal bases U=(I-K)(I+K)^(-1). Respectively (L,T) are approximately (7.265449524614,3.299252671371) and (7.154310622462,3.368460271331). Their defects 3L-4T-8 have opposite signs, checked exactly in Q(sqrt(3)). Therefore the exact convex mixture found by linear interpolation lies on the visibility line. Its visibility is rigorously in (0.789,0.790), numerically 0.7890743554329, and the twirl characterization ensures equality of the complete effect tuple. Uniform noise is trivially simulable, so every visibility up to this value is simulable, in particular v0. The certificate is a lower bound on the critical visibility, not an exact optimum.

## Reproduce

Run from this directory:
- python certify_hesse_782.py   (existing exact lower endpoint; requires SymPy)
- python verify_15_hesse_rank_dual.py   (exact upper endpoint; requires SymPy)
- python certify_hesse_double_tetra_user.py
- python verify_hesse_tetra_competitors.py   (requires SymPy)

The first program is the user's original full operator verifier. The second re-derives the two crossings using independent arithmetic and the score formulas above, including exact sign checks and the direct-sum perturbation radius.
