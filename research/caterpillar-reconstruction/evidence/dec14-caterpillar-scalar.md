# Four-color scalar alone: independent gaps and arbitrary blocks

A partial result for Bingham et al., arXiv:2610.31785v1, Conjectures 6.1 and 6.2. No color-usage data beyond **t=1** are needed. This strengthens the companion dec14-caterpillar-blocks.md for large spacings by both removing its use of a three-color palette and reducing its threshold.

Write a caterpillar in canonical nonleaf-spine order as
\[
 B^{e_0} A^{d_1} B^{e_1}\cdots A^{d_r}B^{e_r},
 \qquad e_i,d_j\ge1.
\]
Each B attaches one pendant leaf; A advances one edge on the nonleaf spine. Put \(L=\sum e_i\), the number of leaves, and \(M=\sum d_j\). The scalar F using all four available colors, with no restriction on which colors occur, gives both numbers by dec14-caterpillar-five.md §1. The case \(M=0\) is a star.

**Theorem.** Put
\[
 N=2\cdot4^L,\quad E=48N(50(L+1)+47N),\quad
 R=1+(2L)!\,E,\quad C_L=401^L R .
\]
If every positive spacing \(d_j\) is at least \(C_L\), then F distinguishes this caterpillar from **every** other caterpillar. No restriction on the rival, no shared scaling, and no equality assumption on degrees or block sizes are needed. If on **both** sides every spacing is at least R, the same conclusion holds. The threshold is \(\exp(O(L\log L))\). The result does not settle the conjectures without a gap restriction.

The core inverse theorem in §§2–8 is independent of these thresholds. It takes only four-color spectral coefficients grouped by **one common positive direction**, with arbitrary integer offsets, and recovers the ordered data up to reversal. The companion scalar.py checks small rational comparisons, the bounded calculation at the end, and local series identities. We cite dec14-caterpillar- followed by the file stem for the earlier proofs.

## 1. Reduction to a grouped identity

Use \(x_c=q^c,\ D=\operatorname{diag}(x),\ S=\sum x_c,\ A=\mathbf1 x^{\mathsf T}-D,\ B=SI-D\) on \(c=0,1,2,3\), evaluating the word between \(x^{\mathsf T}\) and \(\mathbf1\). Let \(\lambda_i\) be the eigenvalues of A and
\[
 r_i=(1/(\lambda_i+x_c))_c,\quad
 \mu_i=(r_i^{\mathsf T}D r_i)^{-1},\quad
 K_i(e)=r_i^{\mathsf T}D B^e\mathbf1,\quad
 Z_{ij}(e)=r_i^{\mathsf T}D B^e r_j,\quad H_i(e)=\mu_i Z_{ii}(e).
\]
The amplitude for a list of modes \(\xi\) on the r gaps is, by their projectors,
\[
 C_\xi=K_{\xi_1}(e_0)K_{\xi_r}(e_r)
 \prod_{j=1}^r \mu_{\xi_j}\prod_{j=1}^{r-1}Z_{\xi_j,\xi_{j+1}}(e_j).
\]

First exclude a small rival spacing under the one-sided hypothesis. Use perron §1 with starting budget R instead of L: fold any rival gap less than 400 times the current budget into the adjoining motifs, adding its length to the budget. The budget is at most \(401^{L-1}R\) throughout, so at least one rival gap remains by M. The displayed gaps on both sides now exceed or equal 400 times the actual number of letters in the folded rival motifs. The integral norm estimate in perron §1 gives the exact all-positive-mode identity, and comparing its 3-adic contents there excludes any folding. Thus every spacing on both sides is at least R.

Now expand the two words by their spectral projectors. As in tail §1 and blocks §1, after a common denominator clearing the coefficient outside \(\prod\lambda_{\xi_j}^{d_j}\) has weighted degree at most \(50(L+1)\) (root weight 3, q weight 1). There are at most N columns, using both sides. In any minimal linear dependence over the constants each coordinate difference of their four mass exponents is bounded by E by the Wronskian estimate of tail §1.

Use the spacings of both sides as variables in an affine system: impose equality of total spacing across sides and impose the actual fixed differences of all such exponents in each minimal dependence. Entries of the coefficient matrix are \(0,\pm1\); only the right-hand side needs the bound E. With nonnegative variables this polyhedron is pointed and every vertex has coordinates at most \((2L)!\,E\) by Cramer (only one replaced column). Since all coordinates of the actual solution exceed this bound, the recession cone contains a strictly positive rational vector, by the vertex-plus-recession-cone description for pointed rational polyhedra. Scale it to positive integers \(a_j,a'_j\). Every minimal dependence now has constant direction masses in each mode. Decomposing the signed relation by minimal dependences, then clearing the common factors, gives
\[
 \sum_{\xi:\,w(\xi)=w} C_\xi\prod_j\lambda_{\xi_j}^{\delta_j}
 =
 \sum_{\xi:\,w'(\xi)=w} C'_\xi\prod_j\lambda_{\xi_j}^{\delta'_j},
 \qquad w_i(\xi)=\sum_{j:\xi_j=i}a_j .                       \tag{1}
\]
Here \(\delta=d,\delta'=d'\), but from now on allow arbitrary integral offsets of common total \(\Delta\). Write \(T=\sum a_j=\sum a'_j\), \(T_k=\sum_{j\le k}a_j,\ D_k=\sum_{j\le k}\delta_j\), with \(T_0=D_0=0\).

## 2. Unordered block sizes from negative modes alone

Near \(q=\exp z\), center the color labels at \(3/2\), a common scaling of (1). Denote the mode tending to 3 by + and the other three by i,j,k as needed, with
\[
 \lambda_i=-1-\alpha_i z+O(z^2),\qquad \mu_i=c_i z^2+O(z^3),
\quad (\alpha_i,c_i)=(0,9/80),(\pm\sqrt5/2,1/10).
\]
Use the expansion (3) of blocks §2 with p=3. Specifically put
\[
 f(e)=e(2e-5)/9,\quad b(e)=e(2e^2+6e-17)/162,\quad
 k(e)=1-4e/3,\quad\kappa(e)=f(e)/k(e).
\]
Then \(K_i(e)/3^e=k(e)+\alpha_i f(e)z+O(z^2)\),
\(H_i(e)/3^e=1-\alpha_i e z/3+O(z^2)\), and at a switch between different negative modes,
\[
 B_{ij}(e)=Z_{ij}(e)/\sqrt{H_i(e)H_j(e)}
 =f(e)+(\alpha_i+\alpha_j)b(e)z+O(z^2).
\]

At a mass \(0<u<T\) let \(e_u^+\) be the size \(e_k\) if \(T_k=u\), zero otherwise; \(e_u^-=e_{T-u}^+\). The corresponding true offsets at occupied cuts, as measured from the indicated end, are \(D_u^+=D_k,\ D_u^-=\Delta-D_{T-u}^+\). Denote an oriented cut size and offset by e and D when the choice of end is clear. For it put
\[
 X=D+\kappa(e_{\rm end})-\tfrac13(\sum_{\rm earlier}e_h+e/2),
 \qquad \ell=\Delta+\kappa(e_0)+\kappa(e_r)-\tfrac13\sum_{0<h<r}e_h.
\]
The earlier sum uses only interior cuts, on that side. At a missing cut weighted quantities involving \(f(0),b(0)\) are zero. Write \(\partial\) for first word minus rival.

Take negative modes i,j with masses \(u,T-u\). Divide by the all-j term and \(\mu_i\). At orders zero and one only a single switch can contribute, since each extra run of a negative mode costs an extra \(\mu=O(z^2)\). As in blocks §§2–3 these coefficients give
\[
 \partial\sum f(e)=0,\qquad
 (\alpha_i+\alpha_j)\partial\sum b(e)+
 (\alpha_i-\alpha_j)\partial\sum f(e)X=0,                  \tag{2}
\]
summing over the two orientations of u. Interchanging i and j and taking a pair with nonzero slope sum shows both differences vanish separately.

**The two local sums recover the unordered sizes.** For sizes i,j here (not mode indices), put \(s=i+j,\ F=9\sum f,\ B=162\sum b\). Then
\[
 F=2s^2-5s-4ij,\qquad
 B=3Fs/2+3F-s^3+15s^2/2-2s .
\]
If the same two values arose at total \(s+d,\ d>0\), then d is even by F. Equating the B values gives
\[
 0\ge -4ij=(2d-5)s+(2d^2-15d+4)/3 .
\]
For \(d=2\) this gives \(4ij=s+6\), so \(ij>0,\ ij\ge s-1\) and \(s\le3\). For \(d=4\) it gives \(s\le2\); for d=6 it gives \(s=0\); larger d are impossible. None of these tiny cases solve it by direct substitution. With s fixed the product follows. This recovers every unordered pair, r, and the total interior size.

The two endpoint sizes have known sum from L and known \(k(e_0)k(e_r)\) from the leading term of any all-negative single-mode comparison, so are recovered as an unordered pair as well.

## 3. Remaining local equations

Write
\(x_u=f(e_u^+)-f(e_u^-),\ \beta_u=b(e_u^+)-b(e_u^-)\);
both are antisymmetric under \(u\mapsto T-u\). Distinct sizes have distinct f since their difference is \((i-j)(2(i+j)-5)/9\). Call a position with \(x_u\ne0\) class I if \(x'_u=x_u\), class II otherwise (thus \(x'_u=-x_u\)). Each class is reflection invariant. We recall the following consequences of the four-color parts of blocks §§3–5:
\[
 \partial\sum f(e)X^2=0,                                                   \tag{3}
\]
\[
 \partial(x_u x_v+x_v x_w+x_w x_u)=0\qquad(u,v,w>0,\ u+v+w=T).             \tag{4}
\]
At an asymmetric size position temporarily orient the rival to agree in those sizes. Write i,j for the left and right sizes, \(U=\partial X^+,\ V=\partial X^-\),
\(E_*=\sum_{0<v<u}(e_v^+-e_v^{\prime +})\). Then
\[
 f(i)U+f(j)V=0,\quad
 b(i)U+b(j)V=(f(i)-f(j))\{\partial\Lambda(e_0)+2E_*/9\},                 \tag{5}
\]
where
\(\Lambda(e)=-e(e-1)(2e^2-52e+93)/(27(4e-3)^2)\).
Ignore any missing coordinate. Indeed (3) comes from adding the two quadratic equations for exchanged i,j modes and using the unlike slope-to-weight ratios for the two choices of mode pair; (4) uses all three negative modes at order six. In (5), subtracting the two quadratic equations gives blocks (7); the convolution from (4), blocks (9), cancels exactly the earlier f-differences, yielding (5). None of these uses two different palette sizes.

If both classes occur, let a be the first asymmetric interior position, in I, and b the first in II. By blocks (12), \(a+b<T,\ a+b\in{\rm I}\), \(x_{a+b}=x_a\), and b is the only II position strictly below \(a+b\). This uses only (4) and reflection.

We shall also use a complementary observation with one negative and one positive mode. Put \(W_h=e_h-\tfrac34[h=0\text{ or }h=r]\), where h indexes actual blocks. For each \(0<z_0<T\) the two expressions
\[
 \sum_{u+v=z_0} W^+_u W^-_v (-3)^{D_u^++D_v^-},\qquad
 \sum_{u+v=z_0} W^+_u W^-_v (-3)^{D_u^++D_v^-}
        (\widehat X_u^++\widehat X_v^-)                                   \tag{6}
\]
are known, where the cuts are measured from the left at u and the right at v, including the corresponding endpoint if zero. Use \(\widehat X=X-1/6\) at every interior cut, and \(D=\widehat X=0\) for an endpoint. Missing cuts contribute zero.

Indeed take negative mass \(T-z_0\), positive mass \(z_0\). Divide by the all-positive amplitude times \(\mu_i\), for a negative mode with \(\alpha_i\ne0\). Only one negative run contributes through order one. The leading coefficient (6) up to a fixed nonzero factor is blocks (13). Its individual logarithmic derivative divided by \(\alpha_i\) is
\(\ell-\widehat X_u^+-\widehat X_v^-\). To check this, positive-mode terms are even in z, negative internal diagonal H contributes \(-e/3\), a negative endpoint K contributes \(\kappa(e)\), and a mixed transition contributes \(-(e-1)/6\) by
\(Z_{i,+}=(K_i-K_+)/(\lambda_+-\lambda_i)\).
Note in particular that the shift by \(1/6\) occurs once for each interior cut, not for an endpoint.

## 4. Distinct endpoints and the first asymmetry

We first work with unequal endpoints, aligned without reversal of their sizes. At a first offset mismatch among symmetric occupied size pairs, before any asymmetric size, (2),(3) force an exchange of the two X coordinates, because their two ordinary powers are known. Such a mismatch is impossible: \(\kappa(u_0)-\kappa(v_0)\) is nonintegral for distinct positive endpoint sizes \(u_0,v_0\), as in blocks §6. Indeed
\(\kappa(e)=-e/6+7/24+7/(8(4e-3))\).
For \(u_0>v_0\), integrality requires \(21(u_0-v_0)/((4u_0-3)(4v_0-3))\) integral; only \((6,1),(27,2)\) pass, and both give nonintegral differences.

Suppose the first asymmetric size position a is in II. Reverse the rival temporarily so sizes i,j there now agree, but endpoints interchange. The two changes U,V of (5) are nonintegral for any occupied side, so both i,j are positive by its first equation. We may reverse both words to have \(i>j\). Put \(D_L,D_R\) for offsets there, and primes for the reversed rival. The two equations for first and second moments in (2),(3) imply
\[
 f(i)U+f(j)V=0,\qquad
 2(X^+-X^-)=U-V .
\]
The second follows by subtraction, using \(f(i)U\ne0\), and does not require nonzero total weight. Since earlier sizes on both sides are symmetric and the endpoints interchange, this gives
\[
 D_L+D'_L-D_R-D'_R=(i-j)/3=m .
\]
In (6) at \(z_0=a\) the interior terms agree by the earlier orientation before temporarily reversing. Thus the contributions of just the two pairs involving endpoints agree. Set
\[
 x=-3,\quad
 A=i(v_0-3/4)x^{D_L},\quad B=j(u_0-3/4)x^{D_R},
\]
with \(u_0,v_0\) the left and right endpoint sizes. The primed analogues have endpoint sizes interchanged. Then
\[
 A+B=A'+B',\qquad
 (A+A')/f(i)=(B+B')/f(j),                                            \tag{7}
\]
the latter by comparing the weighted X sums and substituting \(2(X^+-X^-)=U-V\).

Put \(a_1=D_L-D'_R,\ b_1=D'_L-D_R\), so \(a_1+b_1=m\ge1\) and \(a_1-b_1=U+V\ne0\), the latter since \(f(i)\ne f(j)\). Write \(y=x^{a_1},z=x^{b_1}\). Substitute \(A=(i/j)yB', A'=(i/j)zB\) in (7) and eliminate B and B' to get
\[
 (F_i+F_j)(y+z)=2 i(2j-5)yz+2j(2i-5),\qquad F_i=i(2i-5).
\]
Equivalently, with \(d=i-j=3m\),
\[
 2i(2j-5)(y-1)(z-1)=d\{(2d+5)(y+z)-10\}.                         \tag{8}
\]
Either exponent zero is impossible. Interchange the words if needed so \(a_1<b_1\) (this interchanges y,z and the endpoint roles). If \(a_1<0\), since \(F_i+F_j>0\), both multipliers of yz and 1 in the first equation are smaller in absolute value than \(F_i+F_j\), except at \(i=4,j=1\). This follows from \(d\ge3\) and \(2i(2j-5)<0\) only when \(j=1,2\). But \(|y+z|\ge3^{m+1}-1/3>3^m+1\). At \(i=4,j=1\) the only possibility is \(a_1=-1,b_1=2\) by the same bound or substitution. Then \(U+V=-3,\ V=4U\), hence \(\kappa(u_0)-\kappa(v_0)\equiv-3/5\bmod1\). Up to order only \(\{342,4\}\) passes the weaker test of congruence to \(\pm3/5\). To check, take \(u_0>v_0\); \(105(u_0-v_0)/((4u_0-3)(4v_0-3))\) must be a positive integer no larger than 26, with \(v_0\le7\). Solve this linear equation for each possibility and check the residues. Yet (7) gives \(B'/B=(iz-j)/(iy-j)=-15\), impossible for endpoint-weight ratio 105 or its inverse times an integral power of \(-3\).

For \(0<a_1<b_1\), absolute values in (8) and \(|2i(2j-5)|\ge2(d+1)\) give \(3^{a_1}\le3(2d+5)\), using \(|y-1|\ge2|y|/3\) and likewise for z. Also
\[
 (2i(2j-5)(y-1)-d(2d+5))(z-1)=d((2d+5)y+2d-5).
\]
The right side is nonzero, so \(3^{m/2}-1\le3^{b_1}-1\le d(2d+5)(3(2d+5)+1)\). This fails for \(m\ge40\) by substitution and growth. For \(1\le m<40\), (8) has no solutions: plug in each \(a_1=1,\ldots,\lfloor(m-1)/2\rfloor\) and test the quadratic for \(j\ge1\) with \(i=j+3m\), as in scalar.py. This excludes class II at the first asymmetric size.

One further fact used below: if the first asymmetric size a is in I, the X coordinates there agree. In the unequal-endpoint case, all earlier data already agree. If a mismatch arose, (5) with zero right side would require both sides positive and
\[
 b(i)f(j)-b(j)f(i)
 =ij(i-j)(2ij-5i-5j+2)/729=0 .
\]
Equivalently \((2i-5)(2j-5)=21\), giving \(\{3,13\}\) or \(\{4,6\}\). The same derivation of (7) still works with the endpoint weights now unchanged. Therefore
\[
 |f(i)|\,\left|\frac{1-x^U}{1+x^U}\right|
 =
 |f(j)|\,\left|\frac{1-x^V}{1+x^V}\right|.
\]
Each absolute fraction is in \([4/5,2]\) for a nonzero integer exponent, but the larger f divided by the smaller is 91 or \(7/2\), respectively. For **equal endpoints**, (5) again has zero right side and would require the same exceptional pairs. Without requiring any prior offsets, \(2(X^+-X^-)=U-V\) would force \(3\mid i-j\) since the earlier sizes are symmetric, again impossible. This proves the further fact in both cases.

## 5. Three-negative-mode slope equation rules out two orientation classes

When endpoints are equal, orient the words so that a first asymmetric size, if any, is in I. For either endpoint type suppose there are both classes, and take \(a,b\) from §3. For \(0<u<T\) put
\[
 p_u=X^+_u-\ell/2,\quad q_u=X^-_u-\ell/2,\quad
 F_u^+=f(e_u^+),\quad F_u^-=f(e_u^-),\quad
 Y_u=F_u^+p_u-F_u^-q_u .
\]
These indexed F's are local weights, not the original scalar or the unnormalized size polynomial \(F_i\) above. We have \(p_{T-u}=-q_u,\ Y_{T-u}=Y_u\), with weighted terms at missing sides set to zero. Equation (2) gives \(\partial(F_u^+p_u+F_u^-q_u)=0\).

Take \(u,v,w>0,\ u+v+w=T\) with three distinct negative modes of respective slopes \(A,B,C\), a permutation of \(0,\sqrt5/2,-\sqrt5/2\). In (1) divide by the product of the three \(\mu\)'s and the common constant \(3^L k(e_0)k(e_r)(-1)^\Delta\). Through order one the only contributions come from three runs. For order \(u,v,w\), the single-switch logarithmic slopes give the following factor through order one (omit if a cut is absent):
\[
 \big(F_u^+-C\, b(e_u^+)z\big)\big(F_w^--A\,b(e_w^-)z\big)
 \left[1+z\{(A-B)p_u+(C-B)q_w-B\ell/2\}\right].                  \tag{9}
\]
Indeed start from the all-middle term, whose logarithmic slope after stripping its \(\mu\) is \(B\ell\); the two outer runs supply the ratios from blocks (4). Substitute the centered p,q and \(A+B+C=0\).

Sum over the six orders, pairing reversed orders with the same middle. Multiplying the difference of the first slopes by \(-2\), the coefficient of A is the difference of
\[
 R_u=Y_u(x_v+x_w)-Y_v x_w-Y_w x_v-x_u(\beta_v+\beta_w)-\ell x_v x_w/2 ,
\]
and likewise cyclically. For example the two orders with middle v contribute the Y terms by
\(\partial(F_u^+p_u F_w^-+F_u^-q_u F_w^+)=-\partial(Y_u x_w)/2\).
All permutations of the slopes are available, so
\(\partial R_u=\partial R_v=\partial R_w\).
This also holds with repeated weights because the modes, not the weights, label the six orders.

Use \(u=a,\ v=b,\ w=T-a-b\), with \(x_w=-x_a\) and \(x'_b=-x_b\). Taking \(R_u+R_w-2R_v\) and using \(\partial Y_a=0\) from §4 yields
\[
              3x_a\,\partial Y_{a+b}=4x_b(\beta_{a+b}-\beta_a).          \tag{10}
\]
At \(a+b\) the sizes i,j are aligned and \(E_*=e_b^+-e_b^-\ne0\). If one size is zero, (5) is impossible. Both are therefore positive and \(D=2ij-5(i+j)+2\ne0\), again by (5). Put \(P=2(i+j)-5,\ Q=2(e_a^++e_a^-)-5,\ Z=2(e_b^++e_b^-)-5\), all odd. From (5),
\[
 \partial Y_{a+b}
  =\frac{4(2i-5)(2j-5)P}{9D}\,E_* .
\]
Write \(C(i,j)=2(i+j)^2-2ij+6(i+j)-17\), and \(C_a=C(e_a^+,e_a^-)\). Since \(\beta/x=C(i,j)/(18P)\) at this pair and \(x_b=ZE_*/9\), (10) requires
\[
 Z D\{Q C(i,j)-P C_a\}=54 P^2 Q(2i-5)(2j-5).                       \tag{11}
\]
The right side has 2-adic valuation one. On the left the braces are even. If \(i+j\) is even D is even. Otherwise \(e_a^++e_a^-\) is also odd, since \((i-j)P=(e_a^+-e_a^-)Q\); hence \(P\equiv Q\bmod4\) and both C's equal \(-1\bmod4\) because each pair has opposite parities. In either case the left side is divisible by four. This contradiction completes global alignment of all sizes and all direction positions.

## 6. What remains of the offsets

All sizes are now aligned. If the endpoints differ, take the first position where an offset differs. At an unequal size pair (5) with zero right side, followed by the argument for the two exceptional pairs in §4 using (6), rules out any change. At an equal positive pair, a nontrivial exchange of the X's is impossible if the preceding size sums are symmetric. With arbitrary earlier sizes, the required condition instead is
\[
  \kappa(e_0)-\kappa(e_r)-\tfrac13\sum_{v<u}(e_v^+-e_v^-)\in\mathbf Z .
\]
Furthermore (6) at \(z_0=u\), after removing the known interior terms, forces a swap of
\((e_r-3/4)(-3)^{D_u^+}, (e_0-3/4)(-3)^{D_u^-}\):
their sum is known and their product follows from (2). The endpoint-weight ratio would have to be a power of \(-3\). But the displayed integrality requires \(3(\kappa(e_0)-\kappa(e_r))\in\mathbf Z\). Up to order only \((6,1),(27,2)\) are possible by the same test as §4 (with an extra factor three in the denominator allowed: after multiplying the kappa difference by 6 the necessary test is still \(21|e_0-e_r|/((4e_0-3)(4e_r-3))\in\mathbf Z\)). Their weight ratios 21 and 21 are not powers of \(-3\). Thus unequal endpoints are settled.

Assume from now on the endpoints are equal, with common size \(e_0\). Write \(d_u=\partial Y_u\) locally; this d with a mass subscript denotes a **difference**, not an original spacing. If all sizes are symmetric then (2),(3) fix the true offset pairs unordered (the X shifts on the two sides coincide), and the order follows by the formal product argument of blocks §7 with \(p=3\): the two oriented prefix polynomials have known sum, and known product modulo \(t^T\) by (6), so their difference squared is known modulo \(t^T\). The first nonzero term, if below degree \(T/2\), determines the sign up to one global choice and then every difference through degree \(T/2\); if none, only a possible midpoint swap remains. Complementation gives the remaining offsets.

Now let \(I=\{u:x_u\ne0\}\) be nonempty, and \(h=\min I<T/2\). In (9) the aligned sizes remove all \(\partial\beta,\partial x\) terms. Equality of the three \(\partial R\)'s becomes equality of the cyclic expressions
\[
                 d_u(x_v+x_w)-d_v x_w-d_w x_v .
\]
The two independent differences have determinant, on \(d_u-d_w,d_v-d_w\), equal up to sign to \(3(x_ux_v+x_vx_w+x_wx_u)\).

**Every \(d_u\) vanishes on I.** Otherwise choose \(u\in I\) maximizing \(|1/x_u|\), and \(v\in I\) with \(d_v\ne d_u\) (some d is zero by §4 at h). Reflect either index as necessary to make both x-values positive, which does not change d. Their sum is not T. Reflect both simultaneously if needed to get a sum below T, so the two signs still agree. The determinant must vanish, forcing
\(1/x_{u+v}=1/x_u+1/x_v\), impossible by maximality. On I, (2) and \(d_u=0\) give full agreement of all occupied offsets.

Let \(G\) be the subgroup of \(\mathbf Z/T\mathbf Z\) generated by I. Set \(d_0=0\). Then d is constant on cosets of G. In fact translate u by \(v\in I\). If the indices are nonzero and \(u+v<T\), take \(w=T-u-v\). If another of u,w belongs to I and the third does not, the determinant forces equality of all d's. If neither is in I, the same equations give \(d_u=d_w\). The all-I case is immediate; wraparound follows by reflection and translation involving zero is immediate. In particular d vanishes on G.

At any symmetric positive pair the p,q coordinates agree as an unordered pair across the two words by (2),(3), since f is nonzero there. If a genuine offset discrepancy remains, it occurs where \(d_u\ne0\), by exchange of p and q. Choose the smallest such c. It is less than the smallest positive residue of G and hence less than h. The positions \(c,h-c,h+c\) all have the same nonzero d, so all carry symmetric positive sizes. Put \(e=e_c^+=e_c^-,\ f_*=e_{h+c}^+=e_{h+c}^-\), and
\[
 P=p_c-q_c,\qquad Q=p_{h+c}-q_{h+c}.
\]
Both P and Q are nonzero **integers**: they equal a change between same-side true offsets, since sizes and hence the same-side shift are already aligned. We have
\[
 f(e)P=f(f_*)Q,\qquad
 i=e_h^+,\quad j=e_h^-,\qquad i-j=3d,\quad d\in\mathbf Z_{>0}.           \tag{12}
\]
Here we reverse both words if necessary to have \(i>j\). To see the divisibility, the earlier size imbalance at \(h+c\) is just \(i-j\) (there are no other members of I until at least \(h+c\)); the definition of Q therefore gives it. Missing j is allowed.

## 7. Three-mode curvature and the mixed slope

Write \(S_u=p_u+q_u\) at symmetric positive pairs, and set
\[
 \eta_u=b(e_u^+)/f(e_u^+)\quad(x_u=0,\ e_u^+>0),\qquad
 g_h=\beta_h/x_h=\frac{2(i+j)^2-2ij+6(i+j)-17}{18(2i+2j-5)} .
\]
For an asymmetric w use \(g_w=\beta_w/x_w\).

Take three positive masses \(u,v,w\) of total T, with u,v symmetric, \(d_u=d_v\ne0\), and w asymmetric. Comparing **order two** in the normalization of (9) gives
\[
 \eta_u=\eta_v,\qquad
 S_u+S_v=-\ell+2g_w-2Y_w/x_w .                                      \tag{13}
\]
Here are details so that this use of higher jets is explicit. Four-run terms start at this order but agree since their leading terms use only sizes. For three runs with w in the middle, the two reversed orders agree in sum: both outer p,q pairs exchange, their sizes match on opposite ends, and their logarithmic second coefficients are unchanged by position exchange after taking the **difference** between words. More precisely, the second coefficient of a log switch factor in blocks (4) is a universal multiple of X for the two modes plus a size-dependent correction fixed on the same side. The fixed correction cancels directly; the linear-in-X part for an exchanged symmetric cut cancels on summing the two orders when the other cut is symmetric. Quadratic products of first slopes agree because both cuts exchange.

For v in the middle, compare the orders \(u,v,w\) and \(w,v,u\) as a pair, using slopes A,B,C. Their first-order difference between words is
\(-(A-B)d_u x_w/2\).
Their second-order difference divided by this first difference is
\[
 -B\ell/2-C\eta_u-A g_w+\tau(A+B)
                  +(A-B)S_u/2+(C-B)Y_w/x_w .                         \tag{14}
\]
Indeed the three terms preceding \(\tau\) come from the common prefactor and the two b corrections in (9); the logarithmic slope of \(\lambda_i/\lambda_j\) has next coefficient \(\tau(\alpha_i^2-\alpha_j^2)\) for a common \(\tau\), by color reflection. This supplies \(\tau(A+B)\). The remaining two terms are the square and cross product of the two centered slopes in (9); the pure w square is unchanged. This verifies (14) without assuming equality of the X shifts at opposite ends. With u in the middle interchange A and B and replace u by v. The first differences are opposite, so the two ratios agree. Subtracting them for every permutation of the slopes proves (13).

We will also need the case of three symmetric positions, where at least one is discrepant; zero sizes are allowed at the others. The same order-two comparison leaves only the differences of \(Y_uY_v,Y_vY_w,Y_wY_u\). Indeed all square terms cancel by the individual unordered p,q data, and every single linear difference vanishes by symmetry of the other cut. The weights of the three pair terms are proportional to a permutation of \((-1,2,2)\), since for an order with middle slope B the cross term is proportional to \((A-B)(C-B)\). Thus **all three product differences vanish**. This applies also to repeated masses.

Use (13) first with \((u,v,w)=(c,T-c-h,h)\), then with \((c,h-c,T-h)\). Since \(S_{T-u}=-S_u\), it gives
\[
 S_{h+c}-S_c=\ell-2g_h+2Y_h/x_h,\quad
 S_c+S_{h-c}=-\ell+2g_h+2Y_h/x_h,\qquad
                   b(e)/f(e)= b(f_*)/f(f_*).                         \tag{15}
\]
Consequently \(e=f_*\), or they are \(3,13\) or \(4,6\) in some order by §4. By (12), \(p=|P|, q=|Q|\) are either equal or have ratio 91 or \(7/2\), up to reciprocation.

Evaluate (6) at \(z_0=h+c\). All terms apart from the endpoint terms and those at the pair of masses h,c agree in their sums. Indeed if one interior mass exceeds h, the other is less than c, and neither mass has an offset discrepancy by coset constancy. If both are below h, both have symmetric sizes. Their complementary third mass \(T-h-c\) is symmetric too. By the product comparison after (14), if one of their p,q pairs swaps, the other also swaps or has equal entries. Below h the shifts in X are symmetric, so the raw offsets then swap accordingly, leaving both sums unchanged.

Put \(x=-3,\ W=e_0-3/4,\ \Delta_*=D_h^+-D_h^-,\ Z=x^{\Delta_*}\). If j=0 assign an arbitrary dummy integer to \(D_h^-\) (its own weight is zero) and use the same formulas for \(q_h\). At \(h+c\) the earlier imbalance is \(3d\); hence the two original offsets equal \(D^-_{h+c}+d+Q,\ D^-_{h+c}\), and on the rival they equal \(D^-_{h+c}+d,\ D^-_{h+c}+Q\). At c the original offsets are \(D^-_c+P,D^-_c\) and simply exchange. The first sum in (6) therefore gives
\[
 W f_* x^{D^-_{h+c}}(x^d-1)(x^Q-1)
     =e x^{D^-_c+D^-_h}(x^P-1)(iZ-j).                               \tag{16}
\]
In particular \(iZ-j\ne0\). Dividing the second comparison by the common nonzero value in (16) gives
\[
 \widehat X^-_{h+c}+Q\frac{x^Q}{x^Q-1}
 =\widehat X^-_c+P\frac{x^P}{x^P-1}
              +\frac{i Z\widehat X^+_h-j\widehat X^-_h}{iZ-j}.
\]
Set \(A_n=n(x^n+1)/(x^n-1)=A_{-n}\) for nonzero n. Use
\(2\widehat X^-_{h+c}=S_{h+c}+\ell-Q-1/3\)
and similarly at c. By (15), the equation simplifies to
\[
 (\Delta_*-d/2)
     \left\{\frac{F_i}{3d C}-\frac{iZ}{iZ-j}\right\}
         -\frac{i^2+ij+j^2-1}{9 C}
             =\frac{A_p-A_q}{2},\qquad
 C=2i+2j-5,\quad F_i=i(2i-5).                                    \tag{17}
\]
Indeed \(p_h-q_h=\Delta_*-d/2,\ F_i-F_j=3d C\), and the fraction subtracted in (17) is \(g_h-1/6\). The \(1/6\) here is essential because (6) compares a single interior cut to two interior cuts.

## 8. The bounded calculation

We show that (12),(15)–(17) are incompatible. The valuation below is 3-adic and normalized by \(\nu(3)=1\).

Each \(S_c,S_{h+c},S_{h-c}\) lies in \(\tfrac13\mathbf Z\), because the common endpoint kappa cancels in \(X^++X^--\ell\). Likewise \(q_h\in\tfrac16\mathbf Z\). Thus by adding the first two equations in (15), \(12Y_h/x_h\) is integral. Since
\[
      Y_h/x_h=q_h+\frac{F_i}{3dC}(\Delta_*-d/2),
\]
this implies
\[
             dC\mid 2 F_i(2\Delta_*-d).                           \tag{18}
\]
In (17), the part involving \(F_i/(3dC)\) therefore has valuation at least −1. The fraction \((i^2+ij+j^2-1)/(9C)\) has valuation exactly \(-2-\nu(C)\) since \(i\equiv j\bmod3\). Every \(A_p\) is 3-integral. Thus \(2\Delta_*\ne d,\ j>0\), and \(iZ/(iZ-j)\) must have negative valuation. This requires
\[
          \nu(j)-\nu(i)=\Delta_*.
\]
If \(\Delta_*=0\), the term \((-d/2)i/(i-j)=-i/6\) could have valuation no lower than −1, impossible. Hence \(r=|\Delta_*|\ge1\), both i and j are divisible by three, and \(i\ge3^{r+1}\).

Since C is odd and \(8F_i=(4i)(4i-10)\equiv36d^2-25\bmod C\), (18) gives
\[
            C\mid(36d^2-25)(2\Delta_*-d).
\]
Using \(C=4i-6d-5\) yields
\[
 3^{r+1}\le i\le12d^2(d+2r),\qquad r\le d+4,\qquad i\le132d^3 .
\]
The middle inequality follows by testing \(r=d+5\) then geometric growth (the test for \(d=1,2\) is direct, and \(3^{d+6}/(12d^2(3d+10))\) increases from d=2 onward).

Put
\[
 H=\left|i(-3)^{\max(\Delta_*,0)}-j(-3)^{\max(-\Delta_*,0)}\right|
 \le 2i3^r\le i^2,\qquad a=|p-q|,\quad m=\max(p,q).
\]
Then
\[
 3^d\le156H\,3^a,\qquad 3^a\le72\max(1,a)dCH.                        \tag{19}
\]
For the first, (16) expresses H as a rational multiple of
\(\left|(x^d-1)(x^q-1)/(x^p-1)\right|\). The multiplier is \(|W f_*/e|\) times a possibly negative power of 3. The displayed ratio is a 3-unit, so the multiplier has nonnegative valuation. Its reduced denominator is thus at most 52 (when the two sizes agree it is at most four; otherwise both sizes are at most 13). Use \((3^k-1)\ge2\cdot3^k/3,\ (3^k+1)\le4\cdot3^k/3\) for positive k to obtain the bound. For the second, only \(p\ne q\) needs checking. By (17) the denominator of \(A_p-A_q\) divides \(9dCH\). But the denominator of \(A_m\) is at least \((3^m-1)/(2m)\) since \(A_m=m+2m/(x^m-1)\); and that of \(A_{m-a}\) is at most \(3^{m-a}+1\). Therefore \(3^a\le36m dCH\); use \(m\le(7/5)a\).

It follows that \(d<128,\ a<70,\ r\le18\). Indeed \(C\le528d^3,\ H\le132^2 d^6\); if \(d\ge128\), (19) first forces \(a<3d/5\) since
\[
 3^{3d/5}>72(3d/5)d\cdot528d^3\cdot132^2d^6 .
\]
But then \(3^{2d/5}\le156\cdot132^2d^6\), impossible. Both comparisons follow at 128 by direct substitution and increase in strength thereafter. Substituting 128 for d in the second bound of (19) excludes \(a\ge70\). Finally \(3^{r+1}\le132\cdot128^3\) suffices.

The remaining exact check is small. For \(1\le d\le127,\ 1\le r\le18,\ \Delta_*=\pm r\) skip \(2\Delta_*=d\) or \(3^{r+1}>12d^2(d+2r)\). Enumerate the positive divisors C of \((36d^2-25)|2\Delta_*-d|\), retaining those giving positive integral \(j=(C-6d+5)/4,\ i=j+3d\). Require \(3\mid i,\ \nu(j)-\nu(i)=\Delta_*,\ H\ne0\) and (18). Finally test (17) for zero right side and for either order of \((p,q)=(7t,2t),\ 1\le t\le14\); the ratio 91 is excluded by \(a<70\). The companion checker obtains 24,071 divisor candidates, 117 after the valuation filter, nine after (18), and no solutions. All arithmetic is integer or rational. This contradiction rules out the last offset discrepancy and finishes the theorem.

The jet checks use arithmetic modulo 1009 and evaluate 1,440 mixed cases for (6), 720 individual three-mode cases for (9), 360 three-switch comparisons for (13)–(14), and 100 linear reductions for (10). These are sign and normalization checks, not the analytic proof.
