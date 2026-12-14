# An indexed parity signature from the cyclic sum of the three-color palettes

A partial result on Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The four individual three-color polynomials are **not** assumed observable.

Consider caterpillars with at most one leaf attached to each site of the nonleaf spine, with at least two leaf-bearing sites (marks). Their consecutive spacings are 1 or b, for a fixed \(b=2\) or \(4\). Let r count b-spacings (long), s count unit spacings (short), and \(n=2+(b+1)r+2s\) be the order. Use the full principal specialization \(P_T(q,t)\). This gives \(r,s\) by the content argument of dec14-caterpillar-five.md §1.

**Theorem.** For \(n\equiv2,3\pmod4\), if **at least one end** starts with a short spacing, the full polynomial distinguishes the tree within the indicated alphabet, for arbitrary order and arbitrary interior spacings from this alphabet.

In fact for these two residue classes, with or without the endpoint hypothesis, write \(U_j,V_j\) for the one-based position of the \((j+1)\)-st long spacing counted from the respective ends (\(0\le j<r\)). The parity of \(U_j+V_j\) is known for every j. This is indexed by the **rank of a long spacing**, not its position among all spacings. For \(n\equiv2\), and also for \(n\equiv3,b=4\), even the number of odd labels among \(U_j,V_j\) is known.

## 1. Which derivative is observable?

Write \(F(x_0,x_1,x_2)\) for the sum over proper three-colorings with these vertex weights, a symmetric homogeneous polynomial of degree n. The data give
\(\sum_{j=0}^3 F(q^j,q^{j+1\bmod4},q^{j+2\bmod4})\)
(exponents taken modulo four), since this is \([t^3]P+2[t^2]P\). Put \(\iota=\sqrt{-1}\). Apply \(q\,d/dq\) at \(q=\iota\) and factor out \(C_n=\sum_{j=0}^3 j\iota^{nj}\), nonzero if \(4\nmid n\). The result is the directional derivative G of F at \(x=(1,\iota,-1)\) along
\[
                     x'_k=x_k^{1-n}.
\]
Indeed each cyclic rotation scales its weights by \(\iota^j\); in the derivative the sum of \(\iota^{nj}(j+k\bmod4)\) is \(\iota^{-kn}C_n\).

Let \(S=\sum x_c,\ D=\operatorname{diag}(x),\ W_c=S-x_c,\ g_c=x_cW_c,\ A=\mathbf1 x^{\mathsf T}-D,\ K_d=A^d D^{-1}\). With mark colors \(c_j\), F is the sum of products of all \(g_{c_j}\) times the entries \(K_d(c_j,c_{j+1})\) on the intervening spacings. The kernel is symmetric. At the chosen x, \(g_1=0\). Initially only colors 0 and 2 are active. Use
\[
 H=\operatorname{diag}(-1+\iota,-1-\iota),\qquad
 T=K_1|_{\rm active}\ H=\begin{pmatrix}0&-1-\iota\\-1+\iota&0\end{pmatrix}.
\]
Then \(T^2=2I\). The long-gap transfer \(T_b=K_b|_{\rm active}\ H\) satisfies
\[
 T_2=\iota(T-2I),\qquad T_4=\iota(2I-3T).
\]
For variable x, \(T_2=x_1 T+\operatorname{diag}(x_jW_j^2)_{j=0,2}\) with H,T similarly variable. Moreover \(T_4=e_2T_2+2e_3 T\) by \(A^3=e_2 A+2e_3 I\), with \(e_j\) the elementary symmetric functions.

Put \(\lambda=\sqrt2,\ \mu=-\lambda,\ f=b-1\); for \(a=\lambda,\mu\) let \(t_a\) be the eigenvalue of \(T_b\) on the T-eigenspace of a, and \(P_a=(I+T/a)/2\). Use
\[
          z=t_\lambda/t_\mu=\frac{2-f\lambda}{2+f\lambda},\qquad
          k_a=\mathbf1^{\mathsf T}H P_a\mathbf1=a-1 .
\]

## 2. Run notation and derivative identities

For \(r=0\) there is no ambiguity. Assume \(r\ge1\). Write \(h_0,\ldots,h_r\) for the numbers of short spacings before, between and after the long spacings. Thus \(\sum h_j=s\). Put
\[
 E_j=(-1)^{h_0+\cdots+h_j},\quad E_{-1}=1,\quad
 \delta_j=[h_j=0],\quad \epsilon=(-1)^s .
\]
Stars denote quantities of the reversed word. In particular \(E_j^*=\epsilon E_{r-1-j}\). Define
\[
 \rho_j=E_j+E_j^*\ (0\le j<r),\qquad
 \sigma_j=E_j\delta_j+E_j^*\delta_j^*\ (1\le j<r),\qquad
 N=\sum_{j=1}^{r-1}\delta_j ,
\quad
 R=\sum_{j<r}\rho_j z^j,\quad Z=\sum_{1\le j<r}\sigma_j z^j .
\]
Here and below sums with unspecified lower index start at zero. The single quantity \(\delta_0+\delta_r\) is known by the indexed positional contact result in dec14-caterpillar-binary.md §2.

We claim that apart from additive terms depending only on \(r,s,b,\delta_0+\delta_r\), for \(n\equiv2\pmod4\),
\[
                \frac{G}{\mu^s t_\mu^r}
                  =\frac{4\iota(-1)^{b/2+1}}{t_\mu}\,R;             \tag{1}
\]
for odd n,
\[
       \frac{G}{-2\iota\mu^s t_\mu^r}
           =-[n\equiv3]\frac{1+z}{2}R
                  +\kappa Z-(\theta_\mu+\epsilon z^r\theta_\lambda)N, \tag{2}
\]
where
\[
\begin{array}{c|cc}
 b&\kappa&\theta_a\\ \hline
 2&2&2\\
 4&-2/7&(18-8a)/49 .
\end{array}
\]

**Active part.** Restrict all marks to the two active colors during differentiation. For variable x decompose \(T_b\) as a scalar matrix plus a multiple of T plus a multiple of \(J=\operatorname{diag}(1,-1)\). Only the last coefficient can affect the order of the letters, since all other matrices commute for every x. That coefficient vanishes at the chosen point. Its derivative for \(b=2\) is the derivative of
\((x_0-x_2)(x_1^2-x_0x_2)/2\), hence 4 for \(n\equiv2\), and \(2\iota\eta\) for n odd, with \(\eta=1,-1\) respectively for \(n\equiv1,3\). For \(b=4\) negate it, by \(e_2=-1\). Now \(TJ=-JT\) and \(\mathbf1^{\mathsf T}H P_\lambda J P_\mu\mathbf1=\iota\). Thus switching from \(\lambda\) on the left to \(\mu\) on the right of a differentiated long transfer after j earlier long transfers contributes its derivative coefficient times \(\iota E_j z^j/t_\mu\) in normalization (1). The reverse switch is the reflected formula. At \(n\equiv2\), \(g'_1=0\), proving (1). For odd n the active contribution in normalization (2) is \(\eta R/(2+f\lambda)\).

**One inactive mark.** For odd n, \(g'_1=2\iota\). All remaining contributions insert precisely one inactive mark. Its neighboring active arm across a spacing d uses the vector \(K_d|_{\{0,2\},1}\) instead of the transfer matrix \(T_d\). These vectors for \(d=1,2,4\) are respectively \(\mathbf1,-\iota(T+I)\mathbf1,\iota(T-I)\mathbf1\). On mode a the multiplicative correction to the ordinary transfer is therefore
\[
             v_a=1/a\ (d=1),\quad
             u_a=(4+3a)/2\ (d=2),\quad
             u_a=(a-4)/14\ (d=4).
\]
For a missing arm use \(v_a/2\); summing over a gives \(\sum k_av_a/2=1\). Write \(D_a=u_a-v_a\).

For a mark after j long gaps and p short gaps within run \(h_j\), a switch with \(\lambda\) on the left, \(\mu\) on the right contributes, in (2), \(z^j E_{j-1}(-1)^p\) times its two neighboring corrections. The coefficient is one because \(-k_\lambda k_\mu=1\). Summing over \(0\le p\le h_j\) gives
\[
 z^j\left[
 v_\lambda v_\mu(E_{j-1}+E_j)/2
 + D_\lambda v_\mu E_{j-1}+v_\lambda D_\mu E_j
 + D_\lambda D_\mu E_j\delta_j\right],                              \tag{3}
\]
where for \(j=0\) the missing left arm instead has \(D_\lambda=-v_\lambda/2\), and at \(j=r\) analogously for the missing right arm. Indeed only the first and last marks in a run can see a non-short arm on the corresponding side, and both corrections coincide at one mark precisely when \(\delta_j=1\).

In summing (3) the coefficients of \(E_{-1},E_r\) are known. Endpoint terms with \(\delta\), combined with the reversed switch, only use \(\delta_0+\delta_r\), since \(E_0=1\) if \(\delta_0=1\). For the interior terms \(D_\lambda D_\mu=\kappa\); the coefficient of \(E_j z^j,\ 0\le j<r\), before reversal is
\[
             v_\lambda(u_\mu-v_\mu/2)
                +z(u_\lambda-v_\lambda/2)v_\mu
                    =-1/(2+f\lambda).
\]
Adding the reflected switch and the active part yields the first two terms of (2) because \((1+z)/2=2/(2+f\lambda)\).

If both arm modes are a, all spacing factors are constant across the marks; after factoring these out, the correction products sum to
\[
        (s+r+1)v_a^2+(2rD_a-v_a)v_a
             +D_a^2 N-\tfrac12 v_aD_a(\delta_0+\delta_r).
\]
There are two long incidences per long gap and two missing incidences. In (2) the coefficient is \(-k_\mu^2\) or \(-\epsilon z^r k_\lambda^2\) respectively, and \(k_a^2D_a^2=\theta_a\). This proves (2).

## 3. Decoding

When \(n\equiv2\), (1) determines R. At \(b=2\) we have \(0<z=3-2\sqrt2<1/5\); differences of the \(\rho_j\) are at most four in magnitude, so a first nonzero digit cannot be canceled by the tail. At \(b=4\), \(z=(6\sqrt2-11)/7\) has primitive minimal polynomial \(7z^2+22z+7\). Thus any first nonzero coefficient of an integer relation is divisible by seven, impossible again. This gives \(\rho_j\), which counts the parity pair because \(E_j=(-1)^{U_j-j-1}\).

Suppose \(n\equiv3\). Put \(\eta_j=\rho_j/2\), with \(\eta_{-1}=\eta_r=0\), and \(m_j=\eta_j+\eta_{j-1}\) for \(0\le j\le r\). At an interior index \(m_j=E_j[h_j\text{ even}]+E_j^*[h_j^*\text{ even}]\).

For \(b=2\), the expression (2) has integer coefficients in powers of z. At an interior index the coefficient is \(-m_j+2\sigma_j\), of magnitude at most two: each end contributes zero for odd h and one of \(\pm1\) for even h. The coefficient at zero is \(-\eta_0-2N\); that at r is \(\epsilon\) times it. Thus all coefficients are determined: a nonzero difference in the constant term, together with its reflected term, has magnitude at least \(1-z^r\), larger than \(4\sum_{j=1}^{r-1}z^j\) since \(z<1/5\); once it vanishes, the same first-digit bound applies to the interior. The parity of \(\eta_0\) and then, successively, \(\eta_j\) is known. This is the claimed parity of \(U_j+V_j\) since that parity is even exactly when \(\eta_j\ne0\).

## 4. The nonunit ratio case \(n\equiv3,\ b=4\)

Here one must not directly read the coefficients of (2); a carry check is needed. Compare two trees having the same data and use \(\Delta\) for their differences. Assume they are not identical up to reversal. Use the setup in dec14-caterpillar-runs.md §1, which does not use the run bound. Thus, read in from the two ends, the increment lists agree in order across the two trees until a first swap k, and at k−1 each wing has used the same number of longs. This count is positive, since an earlier asymmetry was balanced. In particular \(r\ge3\) since \(k\le(r+s)/2\) and the two length-k portions together contain at least three longs. The labels \(U_0,V_0\) agree individually between the trees. If both wings have used at least two longs before k, the labels at rank 1 agree too. Otherwise one rank-1 label equals k on each tree, and the other is greater. Consequently
\[
       \Delta\eta_0=0,\qquad |\Delta\eta_1|\le1,\quad |\Delta\sigma_1|\le1.
\]
For the last inequality, the greater label cannot be immediately after a rank-0 label (which is below k). At k an immediately preceding long always gives the same sign \((-1)^{k-2}\), if present.

In (2), \(-0.36<z<0\). Using \(|\Delta \eta_j|\le2,\ |\Delta\sigma_j|\le4\) elsewhere, we get
\[
 (\theta_\mu-|z|^r\theta_\lambda)|\Delta N|
 \le (1+z)\left(|z|+\frac{2|z|^2}{1-|z|}\right)
       +\frac27\left(|z|+\frac{4|z|^2}{1-|z|}\right)<1.
\]
Since the factor on the left exceeds \(1/2\), \(|\Delta N|\le1\). Now \(\theta_\mu=(14+4z)/21,\ \theta_\lambda=(14+4/z)/21\). Multiply the difference of (2) by \(-21\) to obtain an integral polynomial vanishing at z, with coefficients at 0 and 1 given by
\[
               14\Delta N,\qquad 21\Delta\eta_1+6\Delta\sigma_1+4\Delta N .
\]
It is divisible in the integers by \(7z^2+22z+7\). The first quotient coefficient is \(2\Delta N\), so the linear coefficient is congruent to \(44\Delta N\) modulo seven. Thus \(\Delta\sigma_1\equiv2\Delta N\bmod7\), forcing \(\Delta N=0\).

After division by three the remaining relation has coefficients \(7\Delta m_j+2\Delta\sigma_j\), setting \(\sigma_0=\sigma_r=0\). If \(\eta_j\) first differs at index h, then \(\Delta\sigma_j=0\) for \(j\le h\): otherwise the first nonzero digit could not be divisible by seven, since \(|\Delta\sigma_j|\le4\). Exchange the words if needed so that \(d=\Delta\eta_h\) is 1 or 2. Comparing the next coefficient with the quotient of the relation by its minimal polynomial gives
\[
                     2\Delta\sigma_{h+1}\equiv d\bmod7 .
\]
For \(d=1\), the two paired signs \(E_h,E_h^*\) have respectively one more positive member on the first tree than on the second. Each contribution to \(\sigma_{h+1}\) selects a subset of those same signs (a zero-length run preserves the sign). Thus \(-1\le\Delta\sigma_{h+1}\le3\), impossible. This argument also permits the empty subset at the boundary.

For \(d=2\), the congruence forces \(\Delta\sigma_{h+1}=1\). Return to the relation before expanding \(1+z\), after dividing by \(z^h\). The term \(2(1+z)\) has magnitude at least \(1.28\), but all remaining terms have total magnitude at most
\[
             2|z|+\frac27\left(|z|+\frac{4|z|^2}{1-|z|}\right)<1.1.
\]
This is impossible too, so all paired signs are recovered.

## 5. From rank parity to reconstruction

If two words are distinct even after reversal, use the first swap k and first unordered conflict i of dec14-caterpillar-runs.md §1 again, with \(i>k\). That argument needs no run hypothesis. Immediately before i each tree has a nearer wing with A earlier long spacings and a more distant wing with B earlier long spacings, \(A<B\). The unordered pair of those cumulative counts agreed at every earlier index, since each position after j spacings equals j plus \(b-1\) times the count of longs. Thus the multiset of all rank-A labels occurring before i agrees between the trees: the number of these labels through any earlier index is the number of wings whose count has reached \(A+1\). Exactly one such label has occurred by i−1.

At i the missing rank-A label is supplied on one tree by a long gap on the nearer wing. On the other the nearer wing takes w consecutive short steps, then supplies the label \(i+w\). A following long exists since both wings must use r longs. Rank parity therefore forces w even, in particular \(w\ge2\).

By the endpoint hypothesis orient the primed tree with its first increment short. Reverse both trees if necessary; in runs.md this may switch which branch gives the initial short in U, but after removal of its leading sign the formulas (3) there are unchanged, with no bound needed on either u or v. Here \(g\ge1\). Compare the linear coefficients in that formula. For \(b=2\) the coefficient in UV is between \(-2\) and 0, and that in \(P'W\) is \(2-[D=1]\) (D denotes the positive separation in runs.md). For \(b=4\) the coefficient in UV is between 0 and 2, that in \(P'W\) is 3. In each case the coefficients differ by a nonzero number of magnitude less than six, contradicting the simultaneous congruences at the two bases. This proves the theorem.

The companion Python replay dec14-caterpillar-cyclic.py checks (1) and (2) modulo 1009 by direct differentiation of all four palettes in the observable sum, over every binary spacing word with 1–10 gaps, a long spacing and \(4\nmid n\). The numbers of checks by order residue \((0,1,2,3)\) are \((0,502,503,521)\) for \(b=2\) and \((0,521,503,502)\) for \(b=4\). These finite checks are not used to infer exact reconstruction.
