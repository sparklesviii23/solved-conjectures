# A continuous nine-ray family passes for all complementary cost orientations

Let \(|t|=1\), \(\omega=e^{2\pi i/3}\), and take the three cyclic shifts of \((0,1,-t\omega^k)/\sqrt2\), \(k=0,1,2\). Give the nine rays weights \(1/3\). For **every** phase \(t\) and every pivot \(i\), the conditional ordinary volume-polar leakage matrix on its complement obeys
\[
 K_i\preceq \frac{981}{12500}(I-P_i)<\frac{I-P_i}{12}.
\]
Consequently \(v=3/4\) passes on this contact family with arbitrary cost traces, spectra, and independent orientations. The statement concerns the indicated contact geometries. [Exact constants](phase.py)

The phase sum \(1+\omega+\omega^2=0\) proves tightness. Squared overlap is \(1/4\) between distinct rays: for rays with the same zero coordinate this follows from \(|1+\omega|=1\), and rays in different groups have one common coordinate. Cyclic coordinate shifts and clock phases act transitively, so consider the pivot with missing coordinate zero. The unitary \(\operatorname{diag}(\omega,1,1)\) fixes the pivot and permutes the nine labeled rays up to phases. Conditional polar sampling respects such relabeling and common unitaries. The two eigenaxes of \(K_i\) are therefore the missing-coordinate axis and the unique line orthogonal to the pivot in its coordinate plane.

At \(t=1\), the qutrit Fourier unitary fixes the pivot ray and permutes its Weyl orbit, since it interchanges shift and clock up to inversion. It sends the missing coordinate \(e_0\) to \((1,1,1)/\sqrt3\), which has nonzero components on both complementary axes. Commutation forces \(K_i=k_H(I-P_i)\). The exact Hesse isotropic calculation encloses \(6895/100000<k_H<6896/100000\). [Hesse check](../obstruction/verify_obstruction.py)

For fixed pivot there is one pair with all three rays in the same coordinate plane, of zero determinant. There are 18 pairs giving triples in exactly two groups. Their Gram determinants are \(3/8\). Two rays in one group span their coordinate plane with squared area \(3/4\), and the third has squared component \(1/2\) outside it. Every such triple is obtained from its \(t=1\) triple by diagonal row phases and column phases. The two distinct occupied coordinate pairs form a tree on the three coordinate positions. Assign row phases successively along its two edges to remove \(t\), then adjust each column phase. This transformation fixes the missing coordinate projector. It preserves both the total projected length and the missing-coordinate component of each polar column. The combined conditional probability of these 18 pairs is \(3/4\).

The other nine pairs give triples with one ray from each group, with combined conditional probability \(1/4\) by Cauchy–Binet. Order their columns by missing coordinate. Up to phases the matrix has a cyclic subdiagonal of \(1/\sqrt2\) and a second cyclic subdiagonal of \(-p_j/\sqrt2\), with \(|p_j|=1\). Pick \(\eta^3=\prod_jp_j\); diagonal row and column phases reduce the matrix to \((S-\eta S^2)/\sqrt2\), where \(S\) is the three-cycle. Indeed the three row phases can solve \(p_j u_{j+2}/u_{j+1}=\eta\), and column phases then restore the first subdiagonal. Degenerate triples have zero sampling probability. Otherwise take \(\eta=e^{i\theta}\), \(0<\theta<2\pi/3\). Its \(k\)th Fourier eigenvalue has the phase of \(\omega^k(1-\eta\omega^k)\), which is \(-i e^{i\theta/2}(-1)^k\). Here all three half-angle sines are positive. Each diagonal entry of the polar has modulus \(1/3\), being the average of the three phases. Thus the missing-coordinate leakage from this class is exactly \(1/36\) per pivot for every \(t\). Adding the unchanged two-group contribution shows that the first eigenvalue of \(K_i\) remains \(k_H\).

For the trace, each positive Hesse triple of determinant \(3/8\) has the same polar overlap with its pivot. Its Gram matrix can be rephased to circulant form because all three off-diagonal moduli agree. The diagonal of its square root is one third the trace of that square root. Its eigenvalues are determined by the three overlaps and determinant, so the projected squared length is exactly \(2k_H\) on each such Hesse triple. The two-group contribution is therefore \(2(3/4)k_H\) for all \(t\). On the remaining triples apply the verified isotropic-node bound from the polynomial with \(x=y=z=1/4,\ p_j=p_k=3/8,\ d=1/4\). Twice the isotropic cost gives total projected squared length. The sum of \(c_jc_k\) over these nine pairs is one, and the sum after multiplying by \(\delta\) is \(1/4\). Subtracting the missing eigenvalue from the trace gives
\[
 \lambda_{\mathrm{other}}
 \le \tfrac12 k_H+2(19/2000)+2(1/20)(1/4)
 <981/12500 .
\]
The same cap covers \(k_H\). [Universal polynomial proof](Polynomial.md)

There is also a neighborhood statement. Keep the actual reference ensemble, whose reported effect \(F_i\) has trace \(c_i=1/3\). If a matched new contact has projector \(P_i'\) and \(\|P_i-P_i'\|_{\rm op}\le r\), then
\[
 \|F_i^{1/2}(I-P_i')\|\le\sqrt{c_i}\bigl(\sqrt{981/12500}+r\bigr).
\]
The exact square check at \(r=17/2000\) puts the squared parenthesis below \(1/12\). This proves a passing measurement for all such matched contact tuples, independently of their cost orientations. The nearby statement uses the reference ensemble.
