# Pointwise estimate and exact sign checks

Use [the notation of the theorem](Result.md). For an independent triple,
\[
 \frac13\sum_{i\text{ marked}}\|Z_i\|^2
 \le .023\sum_{\rm pairs}(x-1/4)^2+.18R_0 .                              \tag{4}
\]
Only the estimate multiplied by $D$ is needed at singular triples.

## Polar formula

Let $x,y$ denote the squared overlaps incident to the mark and $z$ the opposite squared overlap. Set $e=(x+y)/2$, $l=2-2e$, $d=D$, $g=(U-3)/2$, $w=\sqrt{d/U}$. Put $Z=(z_j+z_k)(z_j+z_k)^*$ with $z_j$ as in the main note. Write $\tau=\operatorname{tr}Z=d-1+4e+z-4e^2$. The plane matrix $B$ has trace $l$ and determinant $d$. In particular $Z=xY_j+yY_k+C$.

With $F=P_i+P_j+P_k$, the polar column equals
\[
 F^{-1/2}r_i=(F+gI)(F+wI)^{-1}r_i/\sqrt U.
\]
Indeed the singular values have elementary symmetric functions $\sqrt U,g,\sqrt d$. Apply their cubic to each positive singular value. Also $3-x-y-z=g^2-2Uw$ and $\det(F+wI)=w(g-w)^2$. Block inversion along the marked ray gives
\[
 p=d\operatorname{tr} L_i=d-w^2(g+l+Uw)^2/(g-w)^2,\quad
 d L_i=\operatorname{adj}(B+wI)\, Z\,\operatorname{adj}(B+wI)/(g-w)^2 .
\]
For a two by two Hermitian matrix $M$,
$\operatorname{tf}(MZM)=\det M\operatorname{tf}Z+\operatorname{tr}(MZ)\operatorname{tf}M$, by diagonalizing $M$. Since $\operatorname{tr}(\operatorname{adj}(B)Z)=2ed$, it follows that
\[
 \operatorname{tf}(dL_i)=\operatorname{tf}(A Z-B' B),\quad
 A=\frac{d+lw+w^2}{(g-w)^2},\qquad B'=\frac{2de+w\tau}{(g-w)^2}.
\]
Define $a,b$ by evaluating $A,B'$ at $U=T,\ w=(T-6)/8,\ x=y=z=1/4$ and set $c=a/4-b$. At this point $d=3/8$ by $T(T-6)^2=24$, $\tau=3/8$ and $\operatorname{tf}(dL_i)=\operatorname{tf}(aC+cB)$. Also $p=d(1-T/9)$.

## Expansion before averaging

Write $\delta=d-1+x+y+z$, $k=\operatorname{tr}C=\delta-2xy$, $q=A\tau-B'l$. Then
\[
\begin{split}
 \|Z_i\|^2={}&p^2-q^2+(q-ak-cl)^2+(p-d(1-T/9))^2\\
 &+4d\big[(a^2-2aA)xy-c^2-2c(B'-Ae)\big].                              \tag{5}
\end{split}
\]
For verification, let $(M,N)=2\operatorname{tr}(MN)-\operatorname{tr}M\operatorname{tr}N$. The required products are
\[
 (B,B)=l^2-4d,\quad (C,C)=k^2+4xyd,\quad (B,C)=lk,
 \quad (Z,B)=\tau l-4ed,\quad (Z,C)=\tau k+4xyd.
\]
They follow by writing $B,C,Z$ in the two projected ket columns, whose squared determinant is $d$. In these coordinates the coefficient matrices are respectively $I$, a purely off-diagonal Hermitian matrix with squared off-diagonal modulus $xy$, and that same matrix plus $\operatorname{diag}(x,y)$. Polarize the two by two determinant. Finally $(dL_i,dL_i)=p^2$ by rank at most one. These identities give (5).

## Symmetric reduction

Set $r=(x+y+z)/3$, $h=z-r$, and let $V$ and $\eta$ be the mean square and product of the three deviations from $r$. On cycling the mark,
\[
 \overline h=0,\quad\overline{h^2}=V,\quad\overline{h^3}=\eta,\quad
 \overline{h^4}=3V^2/2,\qquad
 e=r-h/2,\quad xy=r^2-rh+h^2-3V/2.
\]
The mean of (5) has form $F_0+F_1 V+F_2\eta+F_3 V^2$. To check the expansion in [verify.py](verify.py), put $\zeta=w/g^2$ and clear the common denominator $J=(1-\zeta g)^2$ of $A,B',p,q$. The program variables A,B,p,q are their numerators at $h=0$. The linear and quadratic coefficients of $Jp$ are p1,p2, those of $Jq$ are q1,p2. The numerator $J(q-ak-cl)$ is $\mathtt{f}+\mathtt{f1}h+\mathtt{f2}h^2-3aJV$, and $JA$ has linear coefficient $\zeta$. Substituting these into (5) gives const,var,skew,sq equal to $J^2(F_0,F_1,F_2,F_3)$. In particular sq is positive, as $1.5\,\mathtt{f2}^2-6aJ\,\mathtt{f2}+9a^2J^2=1.5(\mathtt{f2}-2aJ)^2+3a^2J^2$.

For $V>0$ the elementary bounds are
\[
 -r/2\le\eta/V\le(1-r)/2,\qquad
 V\le2r^2,\quad V\le2(1-r)^2,\quad 2rV\le4r^3-\delta^2.
\]
For the lower ratio bound, a negative product comes from deviations $-u,b',c'$ with $b',c'\ge0$, $b'+c'=u\le r$. Then $b'c'\le u^2/4$ and $V\ge u^2/2$. Apply the same argument to the complementary overlaps for the upper bound. Nonnegative overlaps with sum $3r$ have sum of squares at most $9r^2$, and the complement gives the second variance bound. Finally $\eta/V\le r$ since any positive deviation is at most $2r$ and the same ratio argument applies. The real part of the cyclic overlap product is $\delta/2$, so $\delta^2/4\le xyz=r^3-3rV/2+\eta\le r^3-rV/2$.

The target is $.023(3V+s^2/3)+.18R_0$. By convexity in $V$ at fixed $\eta/V$, it suffices to check zero and an upper endpoint for both extreme ratios. The checker uses $2r^2$ up to $r=1/10$, $(4r^3-\delta^2)/(2r)$ from $1/10$ through $1/2$, and $2(1-r)^2$ thereafter. Rational denominators are cleared by squares.

## Verification domain and algorithm

The spectral arithmetic in [the earlier proof](../qutrit-volume-coercivity/Result.md) gives $3<U\le9$ and $0\le\zeta\le1/(3U)$, so $J>0$. Work on the unit square $U=3+6X,\ \zeta=Y/9$ and discard boxes only by strict polynomial signs implying violation of one of these guards or the following ones.
\[
 0\le r\le1,\quad \delta^2\le4r^3,\quad
 \text{the selected interval for }r.
\]
Test 0 is the zero-variance inequality. Tests 1 through 6 use the stated upper endpoints in order of middle, high, low intervals, with the two ratio endpoints for each.

The coefficient intervals use a common scale of $10^{100}$ and outward rounding. The root $T$ is isolated by integer bisection. The conversion of power coefficients to tensor Bernstein coefficients uses nonnegative factors $\binom ij/\binom nj$ for degree $n$, cleared by a common positive multiplier. De Casteljau halving of a coefficient row uses integer sums with the same power of two applied to every output. Thus a nonnegative lower table proves nonnegativity on the box.

One box containing the Hesse point in test 0 uses a positive definite Hessian. At that point value and gradient are exactly zero. For the residual this follows from both squared errors vanishing there. The equal-overlap matrices can be chosen smoothly around it because the cyclic phase has cosine $1/2$ there and the Gram determinant is positive. For $R_0$ it follows by differentiation of $s=2Uw-U(U-6)/4,\ d=Uw^2$, or from its interior minimum zero. The $s^2$ term also has a double zero. In the checker the two tables for the signed polynomial and its negative have identical scaling. The second differences bound the Hessian entries on the rescaled box. For degrees $n,m$, if xx, yy are the lower pure second differences and xy bounds the absolute mixed first differences, positive definiteness follows from positive xx, yy and
\[
 (n-1)(m-1)\,\mathtt{xx}\,\mathtt{yy}>nm\,\mathtt{xy}^2.
\]
The test requires enclosure of both Hesse coordinates inside this box. The run aborts on any unresolved box. See [the recorded checks](proof.log).
