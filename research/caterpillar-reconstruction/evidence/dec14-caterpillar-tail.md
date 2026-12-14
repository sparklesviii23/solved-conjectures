# One long bare end, against all caterpillars

This is a partial theorem on Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. In fact **the four-color specialization at \(t=1\) suffices in this regime**. The bound is deliberately very coarse.

Use the canonical word from dec14-caterpillar-root.md: B adds a pendant neighbor, A advances along the nonleaf spine. A canonical word starts and ends in B; it is unique modulo reversal. Use \(x=(1,q,q^2,q^3)^{\mathsf T},\ D=\operatorname{diag}(x),\ S=\sum x_i\), and
\[
 A=\mathbf1x^{\mathsf T}-D,\qquad B=SI-D,\qquad F(U)=x^{\mathsf T}U\mathbf1 .
\]
Both letters are self-adjoint for the bilinear form with matrix \(D\).

**Theorem.** Let \(W\) be any canonical word of length \(h\ge1\). Put
\[
 N=4^h+4,\qquad \rho=10^5 N^2(h+1).
\]
For every \(s>\rho^{h+1}\), the caterpillar with canonical word \(B A^s W\) is distinguished by \(F\) from **every other caterpillar**, including those with no prescribed end stretch. Thus any fixed caterpillar with one end extended by an arbitrarily long bare path is eventually distinguished. Equivalently, in this construction \(h=O(\sqrt{\log s})\) is allowed with a sufficiently small implied constant. The proof does not enumerate possible rivals.

We use two previously proved facts: equality of \(F\) gives equal word length and equal numbers of B's (dec14-caterpillar-five.md §1); and equality of oriented root vectors \(U\mathbf1\) implies identical oriented words ending in B (dec14-caterpillar-root.md §2).

## 1. Separation of distant spectral monomials

Write \(e_j\) for the elementary symmetric functions of \(x\). The characteristic polynomial of A is
\[
 P(t)=t^4-e_2t^2-2e_3t-3e_4,\qquad e_4=q^6.
\]
At zero its roots have the respective leading terms
\[
 q^{1/2},\quad -q^{1/2},\quad -2q^2,\quad -\tfrac32 q^3 .
\]
Indeed substituting each scale gives simple nonzero roots in the leading equation, so formal recursion works in \(\mathbf C((q^{1/2}))\). At infinity the multiset of roots is \(q^3\) times the one at \(1/q\), by reversing the colors.

The polynomial is irreducible over \(\mathbf C(q)\). A monic factor has polynomial coefficients by integrality and its constant coefficient divides \(3q^6\). A linear factor is impossible: an integer order at zero must be 2 or 3, and the degree at infinity would be 0 or 1. In a splitting into two quadratics, the pair of half-order roots must remain together, by conjugating \(q^{1/2}\) to \(-q^{1/2}\). Their product is a monomial of order 1, so at infinity this pair has degrees 0 and 1. But their sum is a nonzero polynomial of order 2 at zero (negative of the sum of the other roots) and degree at most 1 at infinity.

Write \(\lambda_1,\ldots,\lambda_4\) for the roots and \(v=(1/2,1/2,2,3)\) for their orders at zero. The Galois group is transitive and contains the transposition \((12)\). It follows that the orbit of \(v\) contains both swaps of the last pair and both orders after interchanging the pairs. Indeed the graph of all conjugate transpositions is either connected, in which case these generate the symmetric group, or consists of two disjoint edges permuted transitively. Consequently, for any exponent difference \(d\in\mathbf Z^4\),
\[
 |v'\cdot d|\le C \ \text{for every conjugate }v'
 \quad\Longrightarrow\quad \max_i|d_i|\le 2C .
\]
Subtracting the two orders bounds the differences inside each pair by \(2C\). Averaging the two orders, and then interchanging the pairs, bounds each pair sum by \(C/2\).

Consider a relation over \(\mathbf C\) among at most \(N\) nonzero terms
\[
 \lambda^e U(q,\lambda_1,\ldots,\lambda_4),\qquad
 \lambda^e=\prod\lambda_i^{e_i}.
\]
Assign weights 1 to \(q\) and 3 to each root, and suppose every polynomial \(U\) has weighted degree at most \(D_0\). Within a minimally dependent set, any two exponent vectors differ in each coordinate by at most
\[
 48N(D_0+47N).
\]
For the proof set \(b_i=P_t(\lambda_i)\) and apply the derivation
\(\mathcal D=(\prod_i\lambda_i b_i)d/dq\). It sends a polynomial expression to one of weight at most 47 more, since the multiplier has weight at most 48 and \(\lambda_i'=-P_q(\lambda_i)/b_i\). Also \(\mathcal D\lambda_i/\lambda_i\) has a polynomial representation of weight at most 47. Thus every column of a Wronskian for these terms can be divided by its monomial \(\lambda^e\), leaving entries of weight at most \(D_0+47N\).

For a minimal dependence of size \(k\), all minors of \(k-1\) columns using rows \(1,\mathcal D,\ldots,\mathcal D^{k-2}\) are nonzero constant multiples of each other. This follows by multilinearity and the Wronskian test: at an ordinary analytic point eliminate to distinct Taylor orders and take the nonzero leading Vandermonde determinant; replacing ordinary derivatives by \(\mathcal D\) is an invertible triangular row change there. Comparing two minors expresses the ratio of the two relevant monomials as a ratio of polynomial expressions of weight at most \(K=N(D_0+47N)\). Every nonzero expression of weight at most \(K\) has order at zero between 0 and \(24K\), under every conjugation: its norm from the splitting field is a nonzero polynomial of degree at most \(24K\) by integrality and the root growth bound at infinity, and no conjugate has a pole at zero. The orbit bound gives the assertion.

In particular, if every exponent in a relation is either zero or greater than \(48N(D_0+47N)\), then **the terms for each fixed support of \(e\) sum to zero separately**. Every relation is a linear combination of minimal relations, by subtracting one at a time to cancel a selected coefficient. This last step does not assume that a minimal zero-*sum* is a minimal linear dependence.

## 2. Isolating the long gaps

Any rival has at most \(h+1\) letters B and at most \(h\) maximal runs of A. Its total number of A's is at least \(s\). One gap is therefore greater than \(\rho^h\). Among the \(h\) intervals \((\rho^j,\rho^{j+1}]\) for \(0\le j<h\), at least one is empty of rival gap lengths. Write \(R=\rho^j\) for its lower endpoint, and express the rival as
\[
 V_0 A^{s_1} V_1\cdots A^{s_k} V_k
\]
where \(k\ge1,\ s_i>\rho R\), and the \(V_i\) are canonical words with at most \(hR+h+1\) letters in total.

In the equality of \(F\), decompose each displayed A power spectrally, and do the same for the single \(A^s\) on the target side. The projectors are \(\Pi_i=\operatorname{adj}(\lambda_i I-A)/b_i\). After multiplication by \((\prod_i b_i)^k\) each term has weight outside the spectral monomial at most
\[
 D_0=3(1+hR+h+1)+36h\le 44(h+1)R
\]
(the weight 9 of each adjugate replaces its denominator of weight 9). There are at most \(4^k+4\le N\) terms. All positive exponents exceed \(48N(D_0+47N)\). Thus support separation applies.

For a root \(\lambda\), let \(r=(1/(\lambda+x_i))_i\). The secular equation \(x^{\mathsf T}r=1\) follows from the rank-one form of A. Write
\[
 d=r^{\mathsf T}Dr,\quad K_U=r^{\mathsf T}D U\mathbf1,
 \qquad H_U=r^{\mathsf T}D U r/d .
\]
These depend on the chosen root. The projector is \(rr^{\mathsf T}D/d\), and \(K_B=\lambda\). None of the \(K_U,H_U\) vanish identically, since they are positive on the positive eigenvalue at positive real \(q\) and the roots are conjugate. For each one-mode support the identity is therefore
\[
 \lambda^{s+1}K_W
 =\lambda^{s_1+\cdots+s_k}\ K_{V_0^{\rm rev}}\ K_{V_k}
 \prod_{j=1}^{k-1}H_{V_j}. \tag{1}
\]

In fact \(s=s_1+\cdots+s_k\). At \(q=1+3z\) take the root with constant term 3, in \(\mathbf Z_{(3)}[[z]]\); the derivative \(P_t(3)|_{q=1}=64\) is a unit there. Its reduction vanishes, and dividing by 3 leaves constant term 1. The vector \(r\) reduces to \(\mathbf1\), and \(d\) reduces to 1. For any canonical motif \(U\), both \(K_U,H_U\), after one division by 3 per B, reduce to the same nonzero polynomial as the normalized \(F(U)\) by the content rule. The two words have equal B totals, so comparing the powers of 3 in (1) gives the asserted equality. Indeed products of the normalized series are nonzero modulo 3 since the residue series ring is a domain.

## 3. A dark eigenvalue at a cube root of unity forbids multiple long gaps

Let \(\omega\) be a primitive cube root of unity. At \(q=\omega\), \(x=(1,\omega,\omega^2,1)^{\mathsf T}\), \(S=1\), and \(P(t)=t^4-2t-3\). Take the branch \(\lambda=-1\) there, a simple root with \(\lambda'=-3\omega^2/2\) by implicit differentiation. Thus
\[
 S+\lambda=0,\qquad (S+\lambda)'=(\omega-1)/2
 \quad\text{at }\omega .
\]
The entries \(r_0,r_3\) have simple poles with opposite leading coefficients, and the other entries are regular. Consequently \(d\) has a double pole, whereas \(K_U\) is regular for every word \(U\), since colors 0 and 3 are interchangeable at \(\omega\). Equivalently use the recursion
\[
 K_\varnothing=1,\qquad K_{AU}=\lambda K_U,\qquad
 K_{BU}=(S+\lambda)K_U-F(U).
\]

**Claim.** Every \(K_U\) has order at most one at this branch. It suffices to check \(K_{BU}\). If \(F(U)(\omega)\ne0\) we are done. Otherwise \(K_U(\omega)\notin 2\mathbf Z[\omega]\), as follows.

In the field \(\mathbf Z[\omega]/2\), colors 0 and 3 cancel: in the sum of proper colorings containing either of them, involute by switching **all** 0 and 3 colors. The remaining two-colorings contribute \(\omega^\Delta+\omega^{-\Delta}\), with \(\Delta\) the signed bipartition difference, taking the root positive. Here arbitrary words, including the empty word, describe a rooted tree by the same A,B convention. Thus vanishing modulo 2 is equivalent to \(3\mid\Delta\). If \(U\) has no B then \(K_U(\omega)=\pm1\). Otherwise write \(U=A^g B U'\). Since advancing A sends \(\Delta\) to \(1-\Delta\) and adding B sends it to \(\Delta-1\), the value for \(U\) is \(\Delta(U')-1\) or \(2-\Delta(U')\) according as \(g\) is even or odd. Therefore \(3\mid\Delta(U)\) forces \(3\nmid\Delta(U')\), and the displayed recursion gives \(K_U(\omega)=\pm F(U')(\omega)\notin2\mathbf Z[\omega]\). Now
\[
 K_{BU}'(\omega)=\tfrac{\omega-1}{2} K_U(\omega)-F'(U)(\omega)
\]
cannot vanish, as \(F'(U)(\omega)\) is integral in \(\mathbf Z[\omega]\) and \(\omega-1\) is nonzero modulo 2. This proves the claim.

Every interior \(H_{V_j}\) has positive order at this branch. Indeed \(H_B=S+\lambda-1/d\) has order one, and for any motif \(B U B\), the vector \(B r\) is regular, so \(H_{B U B}\) has order at least two. Equation (1) and the claim now force either \(k=1\) or \(k=2,\ V_1=B\).

In the latter case use the two-mode supports \(\{i,j\}\) in §2. For \(i\ne j\), \(r_i^{\mathsf T}D B r_j=-1\), since \(B=S I+A-\mathbf1 x^{\mathsf T}\) and the eigenvectors for distinct eigenvalues are orthogonal for \(D\). Here \(r_i\) denotes the whole eigenvector belonging to \(\lambda_i\). Only two assignments occur, and their sum must be zero. Dividing out their common nonzero factors gives
\[
 a_i+a_j=0,\qquad
 a_i=\lambda_i^{s_1-s_2}\,
 \frac{K_{V_0^{\rm rev}}(\lambda_i)}{K_{V_2}(\lambda_i)} .
\]
Four nonzero quantities cannot sum pairwise to zero in characteristic zero. Thus \(k=1\).

## 4. A terminal gap cannot be moved to the interior

It remains to solve
\[
 \lambda K_W=K_U K_V,\qquad U=V_0^{\rm rev},\quad V=V_1. \tag{2}
\]
If either \(U\) or \(V\) equals B, the other has the same \(K\) as \(W\) at every eigenvalue, hence the same rooted vector by the eigenbasis. Rooted injectivity gives exactly the desired isomorphism.

Suppose neither equals B. The following estimates are as real \(q\downarrow0\); denote the three roots with leading terms \(\sqrt q,-2q^2,-3q^3/2\) by \(+,2,3\), respectively, as superscripts of \(K\).

For any canonical motif \(M\ne B\), set \(R_M=|K_M^3/K_M^+|\). Then
\[
 q^{1/2}\ll R_M\ll q^{-3/2}. \tag{3}
\]
At the lower extreme \(R_M=O(q^{1/2})\), one has \(K_M^2/K_M^3=O(1)\); at the upper extreme \(R_M\gg q^{-3/2}\), the same quotient is bounded away from zero. The upper bound in (3) and the upper-extreme implication apply to B as well, since \(K_B=\lambda\) has \(R_B\asymp q^{5/2}\), never at the upper extreme.

To prove this, first observe that entries 2 and 3 of **any** rooted message \(M\mathbf1\) have the same lowest degree in \(q\). In an optimal coloring with root 3 change the root to 2. If the next spine neighbor is 2, interchange 1 and 2 on the maximal initial spine chain alternating 2,1. Its sum does not increase; leaves at those sites and at the root have optimal color 0. Conversely change root 2 to 3, interchanging 2 and 3 on the analogous chain starting at 3 if necessary. The root's own color cost is omitted. Both recolorings preserve propriety at the first unswitched site. Thus these two positive entries have bounded ratios in both directions.

Write \(M=B^d A M'\) with \(d\ge1\), or \(M=B^d\) with \(d\ge2\). In the first case let \(u=M'\mathbf1,\ T=x^{\mathsf T}u,\ p_i=x_i u_i/T\); in the second take \(T=1,\ p_i=0\). The preceding observation implies \(p_3=O(q p_2)\). Put \(v=M\mathbf1/T\), so
\[
 v_i=(S-x_i)^d(1-p_i).
\]
Then \(v_3=1+O(q),\ v_2\asymp1,\ v_1=O(1),\ v_0=O(q^2+q(p_1+p_2))\), the last estimate using \(1-p_0=p_1+p_2+p_3\) in the first case.

The coefficients of \(K_M^+/T=\sum x_i v_i/(\lambda_++x_i)\) are positive of orders \(0,1/2,3/2,5/2\). Thus
\[
 q^{3/2}\ll K_M^+/T\ll q^{1/2}.
\]
At the third root the four coefficients sum to one, and the first three are \(1+O(q^3),1+O(q^2),1+O(q)\). Therefore
\[
 \frac{K_M^3}{T}=v_0+v_1+v_2-2v_3+O(q^2+q p_2)
 =-d q-p_1-p_2+O(q^2+q(p_1+p_2)).
\]
For the error in the first equality use \(v_2-v_3=O(q^2+p_2)\). In particular \(|K_M^3/T|\asymp q+p_1+p_2\), giving (3).

At the second root the coefficients are \(1+O(q^2),1+O(q),-1+O(q),O(q)\). At the lower extreme (3) forces \(p_1+p_2=O(q)\), hence \(v_1,v_2=1+O(q)\) and \(K_M^2/T=O(q)\), as claimed. At the upper extreme \(K_M^+/T=O(q^{3/2})\), forcing \(v_1=O(q)\). Now \(v_2\asymp1\) gives \(|K_M^2/T|\gg1\), as needed.

Finally (2) gives \(R_W\asymp q^{-5/2}R_U R_V\). Thus both \(U,V\) must attain the lower extreme, and \(W\) the upper. But (2) also gives
\[
 \frac{K_W^2}{K_W^3}
 =\frac{\lambda_3}{\lambda_2}
 \frac{K_U^2}{K_U^3}\frac{K_V^2}{K_V^3}=O(q),
\]
contradicting the upper-extreme implication. This completes the proof.
