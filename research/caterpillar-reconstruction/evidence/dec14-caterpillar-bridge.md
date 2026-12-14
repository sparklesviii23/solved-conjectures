# One dominant bare bridge: isolation and two-limb reconstruction

A partial theorem for Bingham et al. Conjecture 6.1, arXiv:2610.31785v1. The rival here is any **subcubic caterpillar**, not an unrestricted caterpillar. References to root, five, binary, tail and spaced are to dec14-caterpillar-*.md in this folder.

Use the canonical word on A (advance on the nonleaf spine) and B (add a pendant leaf) from root §1. The case considered here has no consecutive Bs. Call a B a mark. Oriented limbs are listed starting at the bridge and proceeding towards the far end. Write
\[
 T=U^{\rm rev} A^s V
\]
for canonical nonempty limbs U,V, both starting and ending with B. Let \(h=|U|+|V|\), \(N_0=4^h+4\) and \(\rho=10^5 N_0^2(h+1)\). Suppose \(s>\rho^{h+1}\).

**Theorem.** Any subcubic rival of T with the same four-color specialization at \(t=1\) also has an isolated bridge of length s, and the same unordered pair of limb mark counts. Provided those two counts differ, matching the larger-mark limb to the larger-mark limb, and similarly for the smaller, the following data agree **in order** in each limb:

* which pairs of consecutive marks have distance one;
* the total span of the limb modulo three.

Consequently T is distinguished from **every subcubic rival** if the limb mark counts differ and all distances between consecutive marks **within** each limb are either 1 or 2. Indeed the total span determines that the remaining distances all attain their minimum 2. This consequence needs no assumed size or location of any bridge on the rival. It permits arbitrary, independently ordered binary gap strings on the two sides. If a limb has just one mark, tail gives more, including unrestricted rivals.

## 1. One gap forced

Write \(x=(1,q,q^2,q^3)^{\mathsf T}\), \(D=\operatorname{diag}(x)\), \(S=\sum x_i\), \(A=\mathbf1x^{\mathsf T}-D,\ B=SI-D\), and \(F(W)=x^{\mathsf T}W\mathbf1\). By five §1, equal F gives equal order, number of A's and number of B's. In a subcubic rival the only possible consecutive Bs are at spine ends (a star of this order is not subcubic). They cannot occur here: in binary §1 the two-ended high distance product \(b_0 b_M\) modulo three alone distinguishes the case \(b_0=b_M=1\) from exactly one end equal to two. It does not distinguish two twos; we address that case separately below.

**Endpoint check.** For two or more nonleaves the normalized polynomial \(3^{-L}F(1+3z)\bmod3\) of five §1, with \(L\) the total number of B's, has coefficient of \(z^2\) equal to \((-1)^{m-2}(-2)\ell_1\ell_m\bmod3\), where m counts nonleaf sites. For no consecutive Bs its entire reduction up to the fixed sign \((-1)^{m-1}\) is \(h_L\) of spaced §1 below. A terminal double corresponds to leaving one formerly projected contact unprojected, replacing the intervening N by \(N+P\); here \(P=\mathbf1\mathbf1^{\mathsf T}\) mod three. Two doubled ends thus give
\[
 h_L+2h_{L-1}+h_{L-2}.
\]
Indeed each inserted P splits the chain of marks, and \(h_1=1\). For \(L\ge4\), the difference from \(h_L\) is \(h_{L-2}-h_{L-1}\). This can vanish when \(L=4\), since \(h_2=h_3\); for \(L>4\) it is nonzero because the two successive even-binomial parts \(B_{L-4},B_{L-3}\) differ: \(B_{j+1}-B_j\) is the product of the indeterminate and the odd part of \((1+t)^j\), nonzero for every positive j in characteristic three. When \(L\le4\) with unequal limb counts the singleton-limb case already follows from tail. For the full isolation assertion at \(L=4\), a rival with two doubled ends has no interior marks. Its full span \(M\) is fixed. Writing \(P_0(z)=1+z+\cdots+z^M\), its b-word polynomial is \(P_0(z)+1+z^M\), while the target has \(P_0(z)+z^i+z^j\), \(0<i<j<M\). At \(y=-1/3\) subtract the two H polynomials from fourth §1, rival minus target. The result is
\[
 -\frac{y}{1-y}(2+2y^M-y^i-y^j-y^{M-i}-y^{M-j})+y^M-y^{j-i}>0.
\]
This follows by summing the geometric series from each extra atom to the original all-one word. The first term is at least \(10/27\) and the second at least \(-4/27\) since \(M\ge3\). Hence we can assume the rival has no consecutive Bs.

Apply tail §§1–2, retaining its notation
\[
 r_i=(1/(\lambda_i+x_j))_j,\quad d_i=r_i^{\mathsf T}Dr_i,\quad
 K_W(i)=r_i^{\mathsf T}D W\mathbf1,\quad Z_W(i,j)=r_i^{\mathsf T}D W r_j,\quad H_W(i)=Z_W(i,i)/d_i .
\]
Here \(\lambda_i\) are the roots of the characteristic polynomial of A. The role of the single long stretch is unchanged by the two exterior motifs: the rival has at most h marks and at most h A-runs; the same pigeonhole choice gives \(R\) and a word
\(V_0 A^{s_1} V_1\cdots A^{s_k} V_k\)
with all displayed exponents \(>\rho R\), at most \(hR+h+1\) letters in the remaining motifs, and \(k\ge1\). All motifs start and end in B. The projector bound and support separation are unchanged since the target has h letters outside its displayed stretch. For each eigenvalue the one-mode support identity is now
\[
 \lambda^s K_U K_V
   =\lambda^{s_1+\cdots+s_k}K_{V_0^{\rm rev}} K_{V_k}
     \prod_{j=1}^{k-1}H_{V_j}.
\]
Comparing three-adic contents at \(q=1+3z\) as in tail §2 gives \(s=\sum s_i\). At the dark branch \(q=\omega,\lambda=-1\), tail §3 gives orders between 0 and 1 for each K, order 1 for \(H_B\), and at least 2 for every other interior H. Hence \(k\le3\), with both interior motifs equal to B when \(k=3\).

To rule out \(k=2,3\), take two distinct eigenvalues tending to \(-1\) as real \(q\to1\). They are simple away from 1 near this point: the secular equation \(\sum x_i/(\lambda+x_i)=1\) is strictly decreasing between consecutive distinct poles, with a solution in each bounded interval between them. Thus \(d_i,d_j\to\infty\). For either branch \(K_W\) tends to the same nonzero integer: the recursions \(K_{A W}=\lambda K_W,\ K_{B W}=(S+\lambda)K_W-F(W)\), starting from 1, give a nonzero residue modulo four at \(q=1\), since \(F(W)(1)=4\cdot3^{|W|}\).

For any interior motif U' with m marks at distinct positions \(0=z_1<\cdots<z_m=D'\), both \(Z_{U'}(i,j)\) and \(Z_{U'}(j,i)\) tend to
\[
 (-1)^{D'}3^{m-1}\left[-m+\tfrac43\sum_{r<s}(-3)^{z_s-z_r}\right]\ne0. \tag{3}
\]
Expand \(B=SI+A-\mathbf1 x^{\mathsf T}\), classifying by the first and last rank-one selection. The term with no selection is zero by orthogonality; a single one gives the \(-m\) term. With two distinct extremal selections, the intervening transfer is its original F, namely \(4\cdot3^{\text{intervening length}}\) at 1. This gives the displayed sum. Vanishing would require four to divide m. But if \(m\ge4\), put \(P(y)=\sum y^{z_i}\). Then
\[
 |P(-3)P(-1/3)|\ge(5/8)^2 3^{D'}>9m/4
\]
by the maximal odd-power tail \(1/3+1/27+\cdots=3/8\), and \(D'\ge m-1\ge3\). Vanishing in (3) would bound it above by \(m+3m/4+m/2\) by expansion, impossible.

The support \(\{i,j\}\) must sum to zero, since the target has no such terms. Multiply by \(d_i d_j\). For \(k=2\) the two summands then have identical nonzero limits by (3), a contradiction. For \(k=3\), the two alternating assignments have an extra factor \(1/d_i\) or \(1/d_j\) and vanish in the limit since \(Z_B(i,j)=-1\). The four assignments switching just once have identical nonzero limits, as \(H_B=S+\lambda-1/d\to3\). Again this is impossible.

Thus \(k=1\), the bridge lengths agree exactly, and we have
\[
       K_U(\lambda)K_V(\lambda)=K_{U'}(\lambda)K_{V'}(\lambda)
       \quad \text{at every eigenvalue }\lambda, \tag{4}
\]
where \(U'=V_0^{\rm rev},V'=V_1\).

## 2. Two-limb decoding without assuming binary gaps

For a limb of a marks label its gaps \(d_j\) from the **far end**, \(1\le j<a\); thus
\(U=B A^{d_{a-1}}\cdots B A^{d_1}B\). Let \(m_U=\sum d_j\), \(s_j(U)=[d_j=1]\), extending these indicators by zero for \(j\ge a\). We use only (4), equality of the total spans and equality of the total mark counts in this section.

Use \(q=1+3z\), the symmetric-coordinate matrices \(R=D-uu^{\mathsf T}, V_0=(SI-D)/3,\ u=(q^{j/2})_j\) of spaced §1, where \(V_0\) now denotes a matrix and not a motif. Set
\[
 \kappa_U=3^{-a}(-1)^{m_U}K_U(\lambda),\qquad
 f_U=3^{-a}(-1)^{m_U}F(U).
\]
The normalized products of the \(\kappa\)'s agree. We retain the notation of spaced §1:
\[
 t^2=-z^2,\quad H_j=t^2\big((1+t)^j+(1-t)^j\big)/2,\quad
 h_1=1,\quad h_j=H_{j-2}\ (j\ge2).
\]
All of these h,H formulas are over the residue field of characteristic three. Here t has nothing to do with color usage.

First take the small eigenvalue \(\eta=-\lambda\) of R reducing to zero, with unit eigenvector direction p reducing to \(\mathbf1\), and projector P. Then \(\kappa_U\) equals the normalized symmetric transfer with left boundary \(p^{\mathsf T}/(p^{\mathsf T}u)\) and right boundary u. Since \(p^{\mathsf T}u\equiv1\), it reduces to \(h_a\), as does \(f_U\). Thus the unordered pair of limb counts \(a,b\) is determined by the product \(h_a h_b\) and \(a+b\), by the linear independence in spaced §1. Fix \(a>b\) and align both candidates accordingly. If \(b=1\) the products (4) cancel \(K_B=\lambda\), so the claim follows already by root §2. Assume \(a>b\ge2\) and denote differences of quantities on U versus U' or V versus V' by \(\Delta\).

The small-mode first correction is
\[
 \Delta\kappa_U/3
    \equiv \Delta m_U J_a-\sum_{j=1}^{a-1}
       \Delta s_j(U)h_j h_{a-j},\qquad J_a=H_{a-2}-H_{a-1}. \tag{5}
\]
For clarity this is an identity in the residue field after dividing by 3. To check it, expand each \(R^{d_j}\) by P or \(N=I-P\). A single P visit contributes at this order only when \(d_j=1\), giving the second term as \(\eta/3\equiv-1\). On N use \(v=Nu/3,\ W=(SI-R)/3,\ C=(R-I)/3\), so \(NV_0N=W-3vv^{\mathsf T}\), \(p^{\mathsf T}V_0N/(p^{\mathsf T}u)=-v^{\mathsf T}\), \(NV_0u=-Rv\). With no rank-one correction the N term is \(v^{\mathsf T}R^{m_U+1}W^{a-2}v\). Its difference divided by 3 is \(\Delta m_U v^{\mathsf T}CW^{a-2}v=\Delta m_U J_a\) modulo three. The terms with a rank-one correction contribute no difference modulo nine because \(R|_N\equiv I\).

Next choose a root \(\eta=-\lambda\) with \(w=(S-\eta)/3\equiv1+t\). Such a root exists: on N the integral matrix \(W\) has distinct residual eigenvalues \(1+t,1-t,1\) by spaced §1 (\(C^2v=-z^2v\), and the vector supported on colors 0,3 with opposite entries is in the kernel of C). One can lift over the three-adic completion of \(\mathbf Z_3[\sqrt{-1},z]_{(3)}\), whose residue field contains \(t=\sqrt{-1}\,z\); all needed square roots and simple eigenvalues lift by the unit derivative. The equality (4) holds in the resulting field too.

It is convenient to denote \(-3\kappa_U\) by \(G_U\). For \(U=B A^d U_0,\ d\ge1\), the recursion for K gives exactly
\[
  G_U=w\eta^d G_{U_0}-3 f_{B A^{d-1}U_0},\qquad G_B=\eta .
\]
Indeed \(x^{\mathsf T}A=x^{\mathsf T}B\); the latter f has one extra mark and one less A. In particular \(G_U\equiv(1+t)^{a-1}\). The f in the recursion reduces to \(h_a+[d=1]h_{a-1}\), since at \(d=1\) there is a single unprojected contact at the beginning. As \(\eta\equiv1\bmod3\), dividing the difference by three gives
\[
 \Delta G_U/3 \equiv
 \Delta m_U\,\frac{\eta-1}{3}(1+t)^{a-1}
 -\sum_{j=1}^{a-1}\Delta s_j(U)\,h_j(1+t)^{a-1-j}. \tag{6}
\]
Here \((\eta-1)/3\) is evaluated by reduction.

By (4) the product differences in (6) are zero. The total spans are equal. Hence
\[
 \sum_{j\ge1}(\Delta s_j(U)+\Delta s_j(V))\, h_j(1+t)^{-j}=0.
\]
The \(j=1\) term is isolated by \(t=0\). For \(j\ge2\) divide by \(t^2/(2(1+t)^2)\) and write \(y=(1-t)/(1+t)\). The resulting \(1+y^{j-2}\) are linearly independent. Thus each sum of indicators is known mod three, hence exactly as it lies in \(\{0,1,2\}\).

It remains to orient them. Set \(c_j=\Delta s_j(U)=-\Delta s_j(V)\), zero for \(j\ge b\). Combining (5) for the two limbs yields
\[
 \Delta m_U(J_a h_b-J_b h_a)=
  \sum_{j=1}^{b-1} c_j h_j\big(h_b h_{a-j}-h_a h_{b-j}\big). \tag{7}
\]
The left side has order at least six at \(t=0\). All right-hand terms except the last have order at least six too: for \(j=1<b-1\) the leading degree-four products in parentheses cancel. The last term has order four when \(b>2\), or two when \(b=2\). Hence \(c_{b-1}=0\). At \(t=1\) (equivalently \(y=0\)), for \(1\le j\le b-2\) the jth factor on the right has order \(b-2-j\), because after factoring out nonvanishing powers and constants from the parentheses one obtains
\[
 (1+y^{b-2})(1+y^{a-j-2})-(1+y^{a-2})(1+y^{b-j-2})
  =-y^{b-j-2}(1-y^j)(1-y^{a-b}).
\]
Each \(h_j(1)\ne0\). The nonzero left coefficient \(J_a h_b-J_b h_a\) instead has order \(b-2\), by the same expansion with a one-step upward shift. All orders are distinct. This forces every \(c_j=0\) and \(\Delta m_U=0\bmod3\), as asserted.

## 3. Scope

For equal mark counts, (6) still determines the indexed **sum** of the two contact indicators. Equation (7) no longer supplies their orientation. For arbitrary unequal limbs, contacts and span residues need not determine the nonunit gaps. No conclusion here removes all three restrictions (one dominant gap, subcubic rivals, bounded residual gap alphabet).

The companion dec14-caterpillar-bridge.py checks the small- and active-mode formulas by direct transfer modulo nine for 8,736 limb/specialization combinations and the off-diagonal nonvanishing integer for 8,191 interior patterns. These are sanity checks only.
