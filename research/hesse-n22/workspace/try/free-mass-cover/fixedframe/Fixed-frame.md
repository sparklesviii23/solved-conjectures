# Qutrit free-mass certificates and a strict difference between two frame thresholds

The Weyl orbit of \((0,4,5)/\sqrt{41}\) separates the fixed-kernel test from the projective visibility of an individual measurement. For these exact nine rays **every complementary cost tuple passes at 0.8235**. The POVM formed by these same rays with trace 1/3 has projective visibility **at least 0.81774 and strictly below 0.817845**. Both bounds lie above Hesse. A covering of all physical kernel tuples still suffices for a universal theorem by Helstrom duality.

Run `python3 -IS verify_fixed_frame.pyz` from any directory. The archive stores the exact integer certificates and uses only the standard library. The proposal programs use CVXPY and SciPy. Their solver output has no role in verification.

## Exact compressed mixture and independent ray perturbations

For each multiset the certificate stores a positive integer mass and two integer Hermitian matrices of equal prescribed trace. Subtraction from the common scaled identity recovers the third slot. The verifier checks all principal minors, each slot trace, the matrix sum, and the aggregate projective POVM normalization. The exact qutrit three-effect trace-one theorem identifies each normalized slot tuple as a convex combination of labeled orthonormal bases. One proof uses extremality. Three effects of rank at least two have at least nine supported traceless degrees of freedom against eight independent sum constraints. A rank-one trace-one effect is a projector and the other two commute on its complement, where their trace-one diagonal entries give a binary doubly stochastic matrix.

For an aggregate effect \(F_i\), write \(N=F_i/\operatorname{tr}F_i\), \(P=|p\rangle\langle p|\), \(Q=I-P\), and \(e=\langle p,Np\rangle\). The integer trace and determinant tests on \(QNQ\) give an upper bound \(\lambda\) on its largest complementary eigenvalue. Let \(k^2=\langle p,N^2p\rangle-e^2\). Every unit vector perpendicular to a different ray \(P'\) has squared overlap with \(p\) at most \(r^2=\|P-P'\|_{\rm op}^2\). Splitting that vector into its two components gives
\[
\lambda_{\max}(Q'NQ'|_{Q'})\le \lambda+\max(0,e-\lambda)r^2+2kr.
\]
Testing this bound for each used label certifies every complementary cost on that region. Weights of the physical input may vary arbitrarily, and additional labels can be left unused.

A transfer from any exact physical simulation at visibility \(w\) is sharper. Its aggregate effects have \(N=wP+(1-w)I/3\), hence the exact complementary leakage on a new ray is \((1-w)/3+w\|P'-P\|_{\rm op}^2\). This gives independent radii exceeding 0.1346 at 0.75 and 0.1978 at 0.70 around the entire certified qutrit Weyl–Heisenberg family. The exact flagged qubit tetrahedron gives a radius exceeding 0.0471 at 0.793129. These are coverage of the complementary cost families. The earlier project verifiers supply the respective center simulations. At Hesse itself the normalized signed slack equals \((t_3-v)/9\). The direct simulator attains this and the normalized costs \(A_i=(I-P_i)/18\) certify the opposite inequality using the exact maximal Hesse fidelity \(1+2t_3\).

## Actual simulated POVMs, including independent splits

For a rational reference tuple \(R_i=g_ig_i^*/D^2\), an integer-certified projective mixture \(F_i\), and weight \(0<a<1\), the verifier checks the minimum eigenvalue of
\[
tR_i+(b-t)\operatorname{tr}(R_i)I/3-a\{F_i-(1-b)\operatorname{tr}(F_i)I/3\}
\]
against \((2t-b)\epsilon\), with \(b=1/4\). Replacing \(R_i\) by any normalized tuple of POVM effects \(E_i\) within per-effect operator distance \(\epsilon\) incurs at most that loss. The inverse-depolarized residual \(D_b^{-1}(D_t(E_i)-aF_i)\) is therefore positive and its sum is \((1-a)I\). The Haar-random basis simulation with classical probabilities \(\langle u,E_i u\rangle\) implements \(D_{1/4}\) on every qutrit POVM by the projective second-moment identity. Mixing the two procedures simulates \(D_t(E)\).

For any finite stochastic split with \(\sum_j p_{ij}=1\), use \(p_{ij}F_i\) in the same construction. Independent children satisfying \(\|E_{ij}-p_{ij}R_i\|_{\rm op}\le p_{ij}\epsilon\) obey the same inequalities after scaling. This covers arbitrary ranks and changes in ray direction. Close to the raw reference there is an exact physical frame obtained by common whitening. The verifier bounds the raw sum's deviation from the identity by \(10^{-7}\) in operator norm. For the Weyl (0,4,5) reference it also checks each exact orbit effect is within \(10^{-9}\) by rational enclosure of \(\sqrt3\).

At 0.793129, selected exact results are as follows. Rays use operator-norm distance of unit projectors. Effects use per-effect operator distance from the stored rational reference.

| Reference | Independent ray radius, all complementary costs | Effect radius, actual POVM simulation |
|---|---:|---:|
| Weyl (0,4,5) | 0.100350 | 0.000627 |
| Weyl (0,1,1) | 0.072285 | 0.000325 |
| Archived hard five-label frame | 0.047123 | 0.000207 |
| Archived hard six-label frame | 0.111515 | 0.000690 |
| Perturbed nine-label Hesse descent endpoint | 0.017065 | 0.000017 |

## Direct separating witness and remaining scope

The comparison witness has nine Gaussian-rational Hermitian coefficients. For each of the 165 labeled multisets the verifier checks \(Y+t_j I\succeq W_{i_j}\) by exact principal minors and computes the roof \(\operatorname{tr}Y+\sum_j t_j\). The score of the exact physical (0,4,5) POVM at 0.817845 exceeds all the roofs by more than one millionth. At 0.821 the analogous surplus exceeds one ten-thousandth on the entire per-effect input ball of radius one millionth. On the same rays the independent fixed-kernel mixture still passes at 0.8235. Consequently, locating a pointwise separating witness may require moving the Helstrom-optimal frame away from the separated input.

The numerical descent reoptimizes every label multiset after each move on the complex Parseval manifold. Its six-label and perturbed nine-label endpoints both have direct rational simulation certificates at 0.793129. Universal resolution still requires closure of the untested physical kernel configurations or one strict physical separator below Hesse.

## Moving the witness and the Helstrom contact

Three additional deterministic complex seeds used unrestricted qutrit SDP updates. They start from a seven-ray harmonic equiangular frame with Fourier frequencies 0, 1 and 3, an irregular nine-ray configuration on three different coordinate planes, and a mixed-frequency eight-label frame. A unitary-preserving perturbation breaks the covariance of each seed. Every physical-witness step includes the full qutrit projective hull, and the Helstrom step allows general positive semidefinite effects. Full shared-cost optimization was then run on each saved endpoint.

On the seven-label run, the diagnostic physical-input objective decreased from 0.844573 to 0.816307 over 24 steps. Its exact rational mixture certifies all costs on the reference kernels at 0.805597. The eight-label run approached a vanishing effect. Its saved positive-label kernel configuration passes at 0.828752. The irregular nine-ray run decreased from 0.809552 to 0.793128487. Its full signed-slack solve gave approximately minus 0.00000001154. To test the apparent violation, the standalone verifier constructs the actual cost proposal from rational factors compressed onto nine rational kernel complements. Gaussian elimination gives nine strictly positive frame weights summing the effects to the identity. An explicit rational orthogonal basis on labels 0, 5 and 8 **passes at 0.793131**. This rules out the proposed separator and leaves open the universal coverage of other physical frames.

A global minimizer with positive rank-one effects must have its kernel-cost threshold equal to its input visibility. At a minimizing visibility, every finite input passes so a supporting physical witness also has this input as a Helstrom maximizer. Its complementary costs are nonzero on every positive label. Indeed, if one cost vanishes, subtract that witness label as common gauge. The shifted Helstrom majorant and the projective roof are then zero. Giving one arbitrary vector to label j and the rest to the gauge label forces every witness coefficient to be negative semidefinite. Depolarizing a nonzero such coefficient at visibility below one makes it strictly negative definite, contradicting its contact with a nonzero effect. Every assignment therefore incurs strictly positive surplus when the visibility increases past the common threshold. A certified strict difference between the two thresholds excludes that input as a global minimizer.

## Simulating the two rational counterexamples to fixed triple averaging

The POVM of the 0.72 counterexample to fixed averaging is projectively simulable at **0.8448**. The POVM of the second counterexample, which defeats arithmetic and determinant-weighted averaging at 0.75, is projectively simulable at **0.8390**. Both results concern the exact original physical inputs and allow every witness on their labels.

For each input the verifier reads the integer rays from the original counterexample and checks the positive rational weights give the identity exactly. A mixture of 43 or 31 labeled ternary patterns respectively gives a normalized projective simulation \(F\). Each pattern is a positive unit-trace qutrit ternary POVM after normalization, hence a convex combination of true labeled bases. Given the requested visibility \(t\) and the stored rational mixture coefficient \(a\), for every label the verifier checks
\[
 tE_i-aF_i+\frac{(1/4-t)\operatorname{tr} E_i+(3a/4)\operatorname{tr} F_i}{3}I\succeq0 .
\]
The left side is one quarter of the inverse-depolarized residual. Its sum is \((1-a)I/4\). The Haar-basis simulator at \(1/4\) therefore implements the residual, completing the simulation. These two input lower bounds are independent of how difficult their saved costs are for a particular selector. [Fixed-family obstructions](gram/Gram-ceiling.md)
