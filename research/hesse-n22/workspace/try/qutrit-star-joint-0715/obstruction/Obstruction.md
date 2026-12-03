# An exact nonphysical obstruction and a five-ray consistency inequality

At \(m=1617/5000\), four labels of weight \(w_A=1801/10000\) and five of weight \(w_B=699/12500\) have normalized costs \(s_A=m,\ s_B=9587783/3495000\). There is a rational measure on their unordered pair types that satisfies both exact Parseval row moments, the weight and trace ceilings, and strict binary tests after pinching to each pair plane and its normal. Its upper bound on the fixed Gate 0 mixture \((192,6,1,1)/200\) is **less than \(-127/50000\)**. This is an obstruction to using that fixed mixture with only those relaxed constraints. The pivot-optimized conditional score by itself can be positive. This measure does not rule out retuning the strategy weights.

The atoms are specified by \((24x,24Y,24Z)\), where the directed costs per unit trace are \((1-x)Y,(1-x)Z\). For AA the atoms are \((0,16,16),(8,21,21),(11,23,23)\). For AB they are \((0,0,19),(6,0,2),(11,0,19)\). For BB the single atom is \((15,24,24)\). Within each pair type the masses sum to one. The four directed row constraints fix the remaining four degrees of freedom. The verifier solves the seven-by-seven system over the rationals, checks every mass and every atom, and upper-bounds the optimized-plane radical and the best fixed default at both pivot types. [Exact virtual measure](verify_virtual.py)

## A constraint on five labels that rules out the obstruction

For a physical row \(G_i=A_i/s_i\), let \(u\) be a top eigenvector with eigenvalue \(g\ge1/2\). Fix a subset \(T\) of five labels and put \(X_T=(x_{jk})_{j,k\in T}\). Write \(q_j=|\langle u,\psi_j\rangle|^2\) and \(Q=I-uu^\dagger\). The operators \(QP_jQ\) lie in a real four-dimensional space. There is a real unit vector of coefficients \(b\) on these five labels with \(\sum_j b_j QP_jQ=0\). Consequently
\[
 \lambda_{\min}(X_T)\le \|\textstyle\sum_j b_jP_j\|_F^2
 \le \sum_{j\in T}\|P_j-QP_jQ\|_F^2
 =\sum_{j\in T}(2q_j-q_j^2)
 \le (2/g)\sum_{j\in T}p_{ij}.
\]
This proof applies even to linearly dependent complete contact lists. It yields \(\sum_{j\in T}p_{ij}\ge\lambda_{\min}(X_T)/4\).

For \(\xi\in[0,1]\) compare \(X_T\) to \((1-\xi)I+\xi J\) and use the Frobenius bound on their difference. For any \(\lambda>0\), a pair-profile-compatible affine cut follows:
\[
 4\sum_{j\in T}p_{ij}+
 \frac{1}{4\lambda}\sum_{j\ne k\in T}(x_{jk}-\xi)^2
 \ \ge\ 1-\xi-\lambda.
\]
In particular \(\xi=5/8,\lambda=1/8\) gives right side \(1/4\) and quadratic coefficient \(2\). Summing over all five-label subsets of one distinguished weight or trace group preserves validity.

In the virtual measure every BB off-diagonal overlap equals \(5/8\) and every AB directed cost from A equals zero. Hence the left side of the affine cut vanishes. Even allowing every AB directed cost to rise to its binary ceiling leaves their sum at most \(937969/45211320<3/32\), below the exact Gram requirement. Any actual tuple with the displayed traces satisfying strict binary failure must have
\[
 \sqrt{\sum_{j\ne k\in B}(x_{jk}-5/8)^2}>
 13202369/45211320 .
\]
This excludes a neighborhood of the virtual geometry for all choices of cost orientations. There is also a pair-level contradiction if spectra are shared across all pairs: the AB zeros force \(d_A=0\), the BB saturation forces \(d_B=0\), and the common-determinant binary ceiling is negative on one AB atom. The checker evaluates that determinant independently.

The calculations certify a failure of the simpler relaxation at one interior trace and two explicit ways to eliminate it. They do not identify the global optimum of the full joint relaxation.

## Stronger spectral tail inequality over all cost eigenvectors

For \(N\ge5\) labels choose arbitrary nonnegative weights \(b_j\) and form the Gram matrix \(X_b=(\sqrt{b_jb_k}\,x_{jk})\). Write \(L_4(X_b)\) for the sum of its eigenvalues below the four largest, counting multiplicities. Then every density matrix \(G\) on the qutrit, with \(p_j=\operatorname{tr}(GP_j)\), obeys
\[
 \sum_j b_j(2p_j-p_j^2)\ \ge\ L_4(X_b).
\]
Indeed, for a unit vector \(u\), compression by \(I-uu^\dagger\) is an orthogonal projection of the real Hilbert space of Hermitian matrices onto a four-dimensional subspace. The columns \(\sqrt{b_j}P_j\) have squared singular values equal to the eigenvalues of \(X_b\). Any rank-four approximation loses at least the sum of their squared singular values after the first four. For the compression, its squared approximation error is exactly \(\sum b_j(2q_j-q_j^2)\), where \(q_j=|\langle u,\psi_j\rangle|^2\). Average over a spectral decomposition of \(G\), then apply concavity of \(2q-q^2\) separately to each column. This proves the inequality, including singular Gram matrices and zero weights.

For five unit weights this implies \(2\sum_{j\in T}p_{ij}\ge\lambda_{\min}(X_T)\). Thus the example with BB overlaps \(5/8\) requires at least \(3/16\) on each A row, twice the lower bound needed above. More sharply, letting \(s=\sum_{j\in B}p_{ij}\), Cauchy–Schwarz gives \(2s-s^2/5\ge3/8\). This argument applies to arbitrary positive costs of unit trace independently of their rank or eigenvectors. With \(\xi=5/8\) and \(\lambda=1/8\), the stronger affine cut is
\[
  2\sum_{j\in T}p_{ij}+2\sum_{j\ne k\in T}(x_{jk}-5/8)^2\ge1/4.
\]

## A physical overlap cut excludes the whole 24-grid at these traces

Partition **all** labels into a low-trace group \(A\) and a high-trace group \(B\), of total normalized weights \(a,b\). Suppose binary failure gives each low-to-high row the bound \(\sum_{j\in B}w_jp_{ij}\le\epsilon<1/3\). Then
\[
 \sum_{j,k\in B} w_jw_k(1-x_{jk})\le
 2b\epsilon\max\{2,a/(1/3-\epsilon)\}.
\]
This inequality controls pairwise overlaps inside the entire high group from costs on different, low-group pivots. It holds for arbitrary numbers of rays, individual weights and cost spectra.

To prove it, let \(S=\sum_{j\in B}w_jP_j\), with eigenvalues \(l_1\ge l_2\ge l_3\) and unit bottom eigenvector \(u\). Since \(\mathrm{tr}(SG_i)\le\epsilon\) for \(i\in A\), we have \(l_3\le\epsilon\). Moreover \(S\succeq l_3I+(l_2-l_3)(I-uu^\dagger)\), and \(G_i\le I-P_i\) gives \(1-\langle u,G_i u\rangle\ge\langle u,P_i u\rangle\). Sum the resulting inequalities over \(A\) with weights \(w_i\) and use Parseval along \(u\). This gives
\[
 (l_2-l_3)(1/3-l_3)\le a(\epsilon-l_3).
\]
In particular \(l_2+l_3\le2l_3+a(\epsilon-l_3)/(1/3-\epsilon)\le\epsilon\max\{2,a/(1/3-\epsilon)\}\). Finally the left side of the displayed overlap bound is \(b^2-\mathrm{tr}(S^2)\le2b(l_2+l_3)\).

For the four low and five high weights above, the binary strategy assigning the high kernel ray to its own label and the perpendicular plane to a low label gives \(p_{ij}\le1-2\alpha-\alpha s_B/s_A\). Thus \(\epsilon=b(1-2\alpha-\alpha s_B/s_A)=937969/808500000\). The equally weighted high-label **distinct-pair mean overlap** must be at least \(367003308493/375449719338>23/24\). Since every overlap admitted on the original finite dual grid is at most \(23/24\), this removes *every* measure in that finite relaxation at the stated weights and traces, independently of its strategy score. A physical tuple at these weights and traces can lie outside the grid by including higher overlaps. The continuum conditional-pair rescue in the finite-dual note already covers such physical tuples at this particular profile.

The proof only needs the weighted *average* of the low-row bounds. For unequal traces it applies with
\[
 \epsilon=b(1-2\alpha)-\frac{\alpha}{a}
 \left(\sum_{i\in A}\frac{w_i}{s_i}\right)
 \left(\sum_{j\in B}w_js_j\right).
\]
If this quantity is negative, binary failure is already impossible. For \(0\le\epsilon<1/3\), sum the binary bounds before using the eigenspace projection. The average cost matrix \(a^{-1}\sum_{i\in A} w_iG_i\) has unit trace and its expectation on \(S\) bounds \(l_3\) in exactly the same way. Thus the overlap cut can be implemented for threshold partitions of a general trace profile.
