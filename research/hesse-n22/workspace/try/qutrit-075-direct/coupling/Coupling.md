# Directional leakage and optimized pairs at v = 3/4

The volume-polar loss admits a per-triple upper bound using three squared overlaps, one Gram determinant and two directed pair costs. It includes the indirect path through a third ray. A supporting affine bound uses the pair-cost variables and trace variables of the optimized conditional-pair method. The Hesse fixture at complementary eigenvalues \(79/200,121/200\) passes both versions. Universal coverage by the resulting inequalities remains open.

## Per-triple polar column

Write \(P_i=\psi_i\psi_i^*\), \(\Pi_i=I-P_i\), \(\sum_i c_iP_i=I\), \(A_i=\Pi_i A_i\Pi_i\succeq0\) and \(s_i=\operatorname{tr}A_i\), with \(\sum_i c_i s_i=3\). A triple \(S=\{i,j,k\}\) has probability \(c_i c_j c_k\delta\), where \(\delta=\det G_S\) for \(G_{ab}=\langle\psi_a,\psi_b\rangle\). Conditional on inclusion of \(i\), its probability is \(c_jc_k\delta\). Rank-deficient triples have zero probability. The polar inputs on \(S\) have arbitrary positive squared column weights \(z_i,z_j,z_k\).

Let \(x=x_{ij}\), \(y=x_{ik}\), \(z=x_{jk}\), where \(x_{ab}=|G_{ab}|^2\), and define
\[
r=G_{jk}-G_{ji}G_{ik},\quad R=|r|^2=(1-x)(1-y)-\delta,\quad
\tau=\overline{G_{ji}}\,r\,G_{ki}.
\]
The squared overlaps and determinant give
\[
\tau_{\rm r}=(\delta+x+y+z-1)/2-xy,\qquad
|\tau_{\rm i}|=\sqrt{xyR-\tau_{\rm r}^2}.
\]
For \(T=[\sqrt{z_i}\psi_i,\sqrt{z_j}\psi_j,\sqrt{z_k}\psi_k]\), write \(u,\ell,p\) for the sum, sum of pair products and product of its positive singular values. Set \(D=u\ell-p>0\). These scalars are determined by the same geometry and the column weights:
\[
p=\sqrt{z_i z_j z_k\delta},\quad
t=\sum_{a\in S}z_a,\quad
b_2=z_i z_j(1-x)+z_i z_k(1-y)+z_j z_k(1-z),\quad
\ell=(u^2-t)/2,\quad \ell^2=b_2+2pu.
\]
The polynomial \((u^2-t)^2/4-b_2-2pu\) is strictly convex on \([\sqrt t,\infty)\), is negative at \(\sqrt t\), and has its unique root in \([\sqrt t,\sqrt{3t}]\). Rational bisection with outward enclosures of the radicals therefore certifies \(D\) and the coefficients below.

The polar formula
\[
\operatorname{polar}(T)=\frac{(u^2-\ell)T-TT^*T+upT^{-*}}{D}
\]
follows from the singular-value polynomial \(\sigma^3-u\sigma^2+\ell\sigma-p=0\). The numerator on the singular value \(\sigma\), minus \(D\) and then multiplied by \(\sigma\), equals \(-(\sigma+u)(\sigma^3-u\sigma^2+\ell\sigma-p)\).
Set \(F_j=\Pi_i\psi_j\), \(F_k=\Pi_i\psi_k\), \(C=up/(\sqrt{z_i}\delta)\),
\(J=\sqrt{z_i}z_j+C(1-y)\) and \(L=\sqrt{z_i}z_k+C(1-x)\).
The projected column \(\Pi_i\operatorname{polar}(T)_i\) is
\[
\beta_j F_j+\beta_k F_k,\qquad
D\beta_j=-J G_{ji}+C r G_{ki},\qquad
D\beta_k=-L G_{ki}+C\overline r G_{ji}.
\]
Indeed, the \(j,i\) entry of \(\operatorname{adj}G_S\) is \(G_{jk}G_{ki}-G_{ji}=rG_{ki}-(1-y)G_{ji}\). The \(k,i\) entry gives the other coefficient. Expanding the two squared moduli and the phase-invariant cross coefficient \(q=\overline{\beta_j}\beta_k r\) gives
\[
\begin{aligned}
D^2|\beta_j|^2&=J^2x+C^2Ry-2JC\tau_{\rm r},\\
D^2|\beta_k|^2&=L^2y+C^2Rx-2LC\tau_{\rm r},\\
D^2\operatorname{Re}q&=(JL+C^2R)\tau_{\rm r}-CR(Jx+Ly),\\
D^2|\operatorname{Im}q|&=(JL-C^2R)|\tau_{\rm i}|.
\end{aligned}
\]
The last factor is positive since \(JL\ge C^2(1-x)(1-y)>C^2R\).

## Sharp upper bound from two directed costs

Define \(a=a_{ij}=\operatorname{tr}(A_iP_j)\), \(b=a_{ik}\), and \(d_i=\det(A_i|_{\Pi_i})\). Write \(h=\langle F_j,A_iF_k\rangle\). The \(2\times2\) projected Gram has diagonal \(1-x,1-y\), off-diagonal \(r\), determinant \(\delta\). The cost compression in that basis has diagonal \(a,b\), off-diagonal \(h\), determinant \(\delta d_i\). Taking the trace with the inverse projected Gram gives
\[
H=\operatorname{Re}(\bar r h)=\big[(1-y)a+(1-x)b-\delta s_i\big]/2,\qquad
|h|^2=ab-\delta d_i.
\]
For \(R>0\), the cost \(\langle \operatorname{polar}(T)_i,A_i\operatorname{polar}(T)_i\rangle\) is at most
\[
B_i(j,k)=|\beta_j|^2a+|\beta_k|^2b+
\frac{2}{R}\big[\operatorname{Re}(q)H+
|\operatorname{Im}(q)|\sqrt{R(ab-\delta d_i)-H^2}\big].
\]
This follows by writing \(h/r=(H+\mathrm i\,\operatorname{Im}(\bar r h))/R\). The square root and \(q\) are determined by the scalar input. The upper bound maximizes the unknown sign of the imaginary part. Each sign yields the specified positive compression, trace and determinant whenever the two directed costs and spectrum are physical. It is therefore the sharp bound for these data on this one triple. If \(R=0\), use
\[
B_i(j,k)=|\beta_j|^2a+|\beta_k|^2b+
2|\beta_j\beta_k|\sqrt{ab-\delta d_i}.
\]
Here the phase of \(h\) can be arbitrary. For \(R>0\) the bound gives equality when the triple cycle is real, including the case when one direct overlap vanishes. For such a triple the surviving cofactor term \(C\bar r G_{ji}\) in \(\beta_k\) can still make the \(k\) cost contribute.

Summing gives the universal sufficient test for volume-polar success at \(v=3/4\):
\[
\sum_i c_i\operatorname{tr}(A_iK_i)
\ \le\ \sum_i c_i\sum_{j<k:\,j,k\ne i}c_jc_k\delta\,B_i(j,k)
\ \le\ 1/4.
\]
The first inequality always holds. The second is to be checked on the tuple or the geometric region under consideration.

## Affine bound and the conditional-pair inequalities

Fix a nonnegative lower bound \(e_0\) on the smaller eigenvalue of \(A_i|_{\Pi_i}/s_i\), and let \(A'_i=A_i-e_0 s_i\Pi_i\succeq0\). For \(R>0\), use the real matrix
\[
X=\begin{pmatrix}
a-e_0s_i(1-x)&H-e_0s_iR\\
H-e_0s_iR&R[b-e_0s_i(1-y)]
\end{pmatrix}.
\]
It is positive semidefinite. It is the real part of the cost compression of \(A'_i\) after multiplying the \(k\)-axis by \(\bar r\). Its determinant is therefore at least \(\operatorname{Im}(\bar r h)^2\). For any fixed positive definite real \(X_0\),
\[
|\operatorname{Im}(\bar r h)|\le \sqrt{\det X}
\le \tfrac12\sqrt{\det X_0}\operatorname{tr}(X_0^{-1}X).
\]
The last inequality is the arithmetic-geometric mean bound on the two nonnegative eigenvalues of \(X_0^{-1/2}XX_0^{-1/2}\). Substituting this affine radical bound for the square root in \(B_i(j,k)\) uses only \((a,b,s_i)\) as cost variables. At \(R=0\), the analogous bound \(2|h|\le \theta[a-e_0s_i(1-x)]+\theta^{-1}[b-e_0s_i(1-y)]\) holds for any \(\theta>0\) by positivity of the shifted compression. The \(R=0\) bound is also affine. One may take \(e_0=0\) if no spectral floor is known.

At fixed frame geometry the affine upper bound on aggregate leakage has coefficients on \(s_i\) and \(a_{ij}\). For pivot \(i\) the optimized conditional-pair strategy samples \(j\ne i\) with \(w_{ij}=c_j(1-x_{ij})/2\), summing to one. With default \(d\), its mean surplus at \(3/4\) is
\[
\frac{s_i+s_d+\sum_j w_{ij}s_j}{12}
-\frac{s_d-a_{di}}2-\sum_j w_{ij} C_{\rm opt}(i,j).
\]
The normal average is \(\Pi_i/2\), which retains the positive \(a_{di}/2\) term. Any fixed in-plane axes produce a cost linear in \(a_{ij},a_{ji}\). In fact the compressed \(A_i\) is \(a_{ij}/(1-x_{ij})\) times a fixed rank-one projector, and the same applies to \(A_j\). Since the optimized cost is no greater than the cost of any chosen axes, strict B2 failure implies the corresponding linear constraints for every such axes choice. These and the affine directional upper bound can be added with exact multipliers on the same pair costs. This is a fixed-geometry reduction. A complete Bernstein or profiled certificate over varying geometry additionally needs bounds on directional coefficients that depend on \((x,y,z,\delta)\).

## Using three or more directed costs on one row

If the full complex Gram matrix is available, the unknown sign can often be eliminated across the whole row. For each other label \(t\), define \(p_t=1-x_{it}\) and \(W_t=F_tF_t^*-p_t\Pi_i/2\), where \(F_t=\Pi_i\psi_t\). Their real Hilbert–Schmidt Gram matrix is
\[
M_{ts}=\operatorname{tr}(W_tW_s)=p_t p_s/2-\det G_{its}.
\]
In this formula set the determinant to zero at \(t=s\). Select a maximal independent family \(\mathcal J\) of at most three such \(W_t\). Let \(v_t=a_{it}-s_i p_t/2\) and \(g_t=\operatorname{tr}(W_tK_i)\) on \(\mathcal J\). The polar formula gives \(g_t\) from the full Gram matrix. Explicitly, each triple contributes \(c_jc_k\delta\,|\beta_j\langle F_t,F_j\rangle+\beta_k\langle F_t,F_k\rangle|^2\) to \(\operatorname{tr}(F_tF_t^*K_i)\).

If \(|\mathcal J|=3\), the traceless Hermitian space on \(\Pi_i\) is spanned and the exact loss is
\[
\operatorname{tr}(A_iK_i)=\tfrac12 s_i\operatorname{tr}K_i+v^{\mathsf T} M^{-1}g.
\]
This is affine in the row costs without a supporting tangent. At smaller rank, to the displayed affine expression add
\[
\sqrt{\frac{(s_i-2\lambda_{\min})^2}{2}-v^{\mathsf T} M^{-1}v}\;
\sqrt{\operatorname{tr}(K_i^2)-\frac{(\operatorname{tr}K_i)^2}{2}-g^{\mathsf T}M^{-1}g}
\]
to obtain an upper bound, where \(\lambda_{\min}\) is the smaller complementary eigenvalue of \(A_i\). Both factors are lengths of orthogonal residuals of the traceless matrices. This follows from Hilbert–Schmidt projection and Cauchy–Schwarz. The geometric rank test itself uses only squared overlaps and three-ray determinants. The replay verifies rank three at every Hesse label.

With exact full-Gram evaluation, the B1 and B2 failure conditions at fixed geometry also have a finite second-order cone formulation. For every pair with \(x_{ij}<1\), introduce \(r_{ij}=r_{ji}\) bounded below by the Euclidean length of
\[
\big(\sqrt{1-x_{ij}}\,(a_{ij}+a_{ji}),\ \sqrt{x_{ij}}\,(a_{ij}-a_{ji})\big).
\]
The optimized term in the B2 surplus can then be written as \(\sum_j c_j(a_{ij}+a_{ji}-r_{ij})/4\). Requiring the resulting B2 surplus to be nonpositive for each pivot and default gives linear inequalities in the costs and \(r_{ij}\). Enlarging these lengths only increases the surplus, so feasible auxiliary values exist exactly when the optimized surpluses are nonpositive. On rank-three projected rows the B1 inequality is affine, and the complementary positive semidefinite costs are two-dimensional cones. Thus for fixed rays one can search for an exact dual proof of B1 or B2 coverage while retaining identical physical costs. The coefficients of such a proof depend on the rays.

## Exact replay

On the nine Hesse rays with weights \(c_i=1/3\), the complementary eigenvalues \(79/200,121/200\) give pair costs \(237/800\) on the other rays with the same missing coordinate and \(321/800\) on the rest. Exact Eisenstein arithmetic checks the projective overlaps, tightness, and Gram determinants. At each label the scalar directional envelope is strictly below \(747/10000\), and an affine version using \(e_0=79/200\) is below \(3/40\). Both are below \(1/12\). The affine envelopes are anchored at the fixture's shifted matrix plus \(I/40000\). Every Hesse pair-normal assignment still costs at least \((79/100)(3-\sqrt3)/4>1/4\). The isotropic pair-plane cost is \((2-\sqrt3)/4\), the normal overlaps every label by squared magnitude at most \(1/2\), and the mixed costs dominate \(79/100\) of the isotropic costs.

The five-ray connector has Parseval columns \(e_0/\sqrt2,(e_0\pm e_2)/2,e_1/\sqrt2\pm e_2/2\). For the central label and cost \(A_0=e_1e_1^*\), every product \(x_{0j}a_{0j}\) vanishes. The mixed triples have conditional mass \(1/2\), squared overlaps \((1/2,0,1/6)\), and Gram determinant \(1/3\). The exact central ordinary volume-polar leakage is strictly greater than \(1/108\) and strictly less than \(1/12\). The local formula is exact because there is no unknown mixed cost. Give the first \(e_1/\sqrt2\pm e_2/2\) label the cost with complementary eigenvalues \(3/4,1/4\) and dominant direction \(e_0\), and assign the remaining noncentral labels trace-one isotropic costs. The optimized pair-plane cost for central pivot \(0\) is zero on each sampled pair. Using that first label as default gives surplus exactly \(1/8\).

Run python3 -IS with the absolute path to coupling/verify_coupling.py. The zip replay may include that file at coupling/verify_coupling.py and call its main function. It imports only Python's standard library. All fixture checks use exact rational arithmetic or outward rational square-root intervals.
