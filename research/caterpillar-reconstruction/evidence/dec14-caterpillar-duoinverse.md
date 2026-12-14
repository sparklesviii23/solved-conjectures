# Grouped inverse for two alternating transfer matrices

This is Part II of dec14-caterpillar-duophase.md. It uses only a weakening of the grouped identity (3)–(4) there: sum the two components of each mode mass. The labels of the three negative modes are matched by their **limiting eigenvectors**, not the eigenvalues themselves. All calculations use only four colors.

**Inverse theorem.** Consider two alternating lists of phases 0 and 1, starting and ending with 0. Each phase segment has a positive integer direction a and independently a positive integer true length d. The two lists have equal total direction T and equal true-length totals separately in each phase. For every assignment of modes to segments use summand (3) of duophase.md, with true powers d. If the sums of the summands agree for every prescribed list of four scalar masses \(w_i=\sum_{\xi_j=i}a_j\), the lists of \((a,d)\) agree up to simultaneous reversal.

We first recover the direction list, then the true lengths. The direction list may be viewed as a binary word of T unit steps: horizontal for phase 0 and vertical for phase 1. There is one cut between successive segments. In this note 'order' means power series order at zero unless otherwise stated.

## 1. The local expansions

Write \(q=\exp z\); center the color labels to \(\gamma_c=c-3/2\), i.e. use \(x_c=\exp(\gamma_c z)\), and divide each occupied transfer matrix by 3. These adjustments scale every summand by a common factor by the hypotheses. Keep the notation of duophase for the adjusted quantities, including \(\langle f,g\rangle=f^\top(J/3-I)g\). Then
\[
 g_{s,c}=1+a_s\gamma_c z+(b_s\gamma_c^2+c_s)z^2+O(z^3),\qquad
 (a_0,a_1)=(1,2/3),\quad (b_0,b_1)=(1/2,0).
\]
Here \(c_s\) is color-independent, and \(a_s\) with a phase subscript in formulas for slopes is not a direction length.

One branch, denoted +, has \(\lambda_+=3+O(z^2)\). The three negative branches of each matrix are indexed by the same i, with
\[
 \lambda_{s,i}=-1-a_s\alpha_i z-L_{s,i}z^2+O(z^3),\quad
 \sum_c(\gamma_c-\alpha_i)^{-1}=0,\quad
 C_i=\Big(\sum_c(\gamma_c-\alpha_i)^{-2}\Big)^{-1}.
\]
The pairs \((\alpha_i,C_i)\) are \((0,9/80),(\pm\sqrt5/2,1/10)\); thus
\(\alpha_i^2-\alpha_j^2=-100(C_i-C_j)\). These branches are analytic by the simple-root lifting of \(z\sum_c1/(\lambda+g_{s,c})=3z/\lambda\) after the linear substitution in \(\lambda\). The constant term of the unmultiplied equation gives
\[
 L_{s,i}=b_s\alpha_i^2+c_s+(4b_s-3a_s^2)C_i .
\]
Consequently
\[
 \log(\lambda_{s,i}/\lambda_{s,j})=
 (\alpha_i-\alpha_j)a_s z+(C_i-C_j)b_s^* z^2+O(z^3),
 \qquad (b_0^*,b_1^*)=(-1,188/9).                            \tag{1}
\]

Take the positive-branch eigenvector positive, and on each negative branch normalize the square root in duophase so that
\[
 \psi_{s,i}=\mathrm i\sqrt{C_i}(w_i+O(z)),\quad
 w_{i,c}=(\gamma_c-\alpha_i)^{-1},\qquad \mathrm i^2=-1.
\]
Indeed \(\mu_{s,i}\sim a_s^2 C_i z^2\). The four vectors for each phase are orthonormal in the bilinear form. For a transition from phase 0 to 1,
\[
 \begin{split}
 H_{ij}:=\langle\psi_{0,i},\psi_{1,j}\rangle
   &= h_{ij}z+O(z^2),\qquad
        h_{ij}=\frac{\sqrt{C_i C_j}}{\alpha_i-\alpha_j}\quad(i\ne j\ \text{negative}),\\
 H_{+,i}&=\mathrm i\sqrt{C_i/12}\,z+O(z^2),\qquad
 H_{i,+}=-\mathrm i\sqrt{C_i/12}\,z+O(z^2),\\
 H_{jj}&=1+O(z^2)\qquad\text{for all four labels}.
 \end{split}                                                   \tag{2}
\]
The reverse transition is the transpose. To verify the first line, the first correction inside the negative vector, modulo multiples of \(w_i\), is
\[
 -\frac{b_s}{a_s}({\bf1}+2\alpha_i w_i)
       +(4b_s/a_s-3a_s)C_i w_i^{\,2},
\]
using entrywise squares. Now \(\sum w_i w_j=0\) and \(\sum w_i^2 w_j=1/(C_i(\alpha_i-\alpha_j))\). The difference between the coefficients \(4b_s/a_s-3a_s\) in the two phases is one. The positive vector starts as \(\sqrt{3/4}({\bf1}-a_s\gamma z/4)+O(z^2)\), giving the mixed entries by orthogonality within a phase. The diagonal has no linear term by normalization. Finally the endpoint factor \(L_i\) in (3) of duophase (not the quadratic eigenvalue coefficient) equals \(\lambda_{0,i}\sqrt{\lambda_{0,i}\mu_{0,i}}/3\), since \(\sum B_c l_{0,i,c}=\lambda_{0,i}\). Hence for negative i
\[
          L_i\sim -\mathrm i\sqrt{C_i}\,z/3,\qquad
          L_i/L_+\sim-\tfrac13\,\mathrm i\sqrt{C_i/12}\,z.        \tag{3}
\]

## 2. Direction reconstruction

Let \(s_u\) be \(+1\) for a horizontal-to-vertical turn at \(u\in\{1,\ldots,T-1\}\), \(-1\) for a vertical-to-horizontal turn, and 0 otherwise. Use superscripts \(+,-\) for the word and its reversal (not eigenvalue signs), so \(s^+_u=s_u,\ s^-_u=-s_{T-u}\). Write \(x_u=s_u^+-s_u^-=x_{T-u}\), and \(\Delta\) for original minus rival.

Two distinct negative modes i,j of masses \(u,T-u\) respectively have leading possible order three: the ends cost two and a switch costs one. The order-three coefficient, up to a common nonzero scalar, is \(s_u^++s_u^-\): the off-diagonal sign in (2) is reversed when either the mode order or the phase order is reversed. Thus this signed sum is known at every u. This includes \(u=T-u\): the two labeled orders of modes are both used. Starting with two horizontal steps, these sums determine the count of horizontal steps in every position among the word and its reversal, since a turn contributes the decrease in that count.

Assign the three distinct negative labels i,j,k positive masses u,v,w summing to T. There are six three-run orders contributing at order four, with the term for i,j,k proportional to
\[
 \frac{-s_u^+s_w^-}{(\alpha_i-\alpha_j)(\alpha_j-\alpha_k)}.      \tag{4}
\]
The common multiplier is nonzero by (2)–(3), and includes the product of the three \(C_i\)'s. A run is a maximal interval carrying one mode, even across phase changes. The two orders with the same middle mode together involve \(s_u^+s_w^-+s_u^-s_w^+\). Since signed sums are known, their difference between the words is \(-\Delta(x_u x_w)/2\). Permuting the three labels yields
\[
              \Delta(x_u x_v)=\Delta(x_v x_w)=\Delta(x_w x_u).   \tag{5}
\]
Indeed the middle-label weights are proportional to \((-1/2,1,-1/2)\) and its permutations, spanning the plane of zero sum. Repeated masses cause no difficulty: the corresponding unknowns are then repeated too, and all six orders remain valid.

If the two orientations never diverge as binary step words, the known counts suffice. Otherwise orient the rival to agree at the first divergence, the steps just after some h, where \(x_h\ne0\). At a first subsequent discrepancy in the ordered pair of steps following position b, one would have \(x_b\ne x'_b\), while all earlier x agree. In (5) take \(h,b-h,T-b\). The first two entries are earlier than b and \(x_{T-b}=x_b\). This is impossible. Thus both direction lists agree, including all cuts and their orientations.

## 3. First variation and translated asymmetries

At a cut u let \(A_u,D_u\) be cumulative **true** lengths up through that cut in phases 0 and 1 respectively. Use reversed superscripts as above and extend quantities multiplied by \(s_u\) by zero at noncuts. Write
\[
        X=A+\tfrac23D,\qquad Y=-A+\tfrac{188}{9}D
          =-X+\tfrac{194}{9}D,\qquad Z=A+D .
\]
Use \(\delta_u=s_u\Delta X_u\). At order four in the two-negative comparison of §2 the contributions from two switches are already identical, and the first log derivative of one switch in the length powers uses (1). Thus
\[
             \Delta(s_u^+ X_u^+ + s_u^- X_u^-)=0,\qquad
             \delta_{T-u}=-\delta_u.                           \tag{6}
\]
In particular a nonzero \(\delta_u\) requires two actual cuts.

In (4) at the next order the new terms from three switches are fixed by the direction list. Using mode j as reference, the length variation of an i,j,k order multiplies (4) by
\[
  (\alpha_i-\alpha_j)\Delta X_u^+
        +(\alpha_k-\alpha_j)\Delta X_w^- .
\]
Summing reversed orders and using (6), then summing the three possible middle modes, gives, up to overall sign,
\[
 \frac{\delta_u(x_w-x_v)}{\alpha_j-\alpha_k}
 +\frac{\delta_v(x_u-x_w)}{\alpha_k-\alpha_i}
 +\frac{\delta_w(x_v-x_u)}{\alpha_i-\alpha_j}=0 .
\]
The vectors of reciprocal differences over permutations span the whole space (cyclic permutations of a multiple of \((1,-1/2,1)\) suffice). Hence
\[
        \delta_u\ne0\quad\Longrightarrow\quad
        x_{u+v}=x_v\quad(0<v<T-u).                              \tag{7}
\]

In fact \(\delta_u\ne0\) implies \(x_u=0\). Reflect to \(u<T/2\) by (6). If \(x_u\ne0\), both orientations turn there in opposite ways. Let f(j) be the horizontal indicator at step j in the word minus the indicator in its reversal. Then \(f(1)=0,\ x_j=f(j)-f(j+1)\), and \(f(u+1)=-f(u)=\pm1\). By (7), \(f(u+j)=f(u+1)+f(j)\) for \(1\le j\le T-u\). Taking \(j=u+1\) would give absolute value two.

## 4. Curvature and the asymmetric direction case

The next two-negative comparison yields two useful identities:
\[
 \begin{split}
 \Delta\sum_{\pm}s_u^\pm(X_u^\pm)^2 &=0,\\
 \Delta\sum_{\pm}s_u^\pm Y_u^\pm &= x_u\sum_{a<u}\delta_a .
 \end{split}                                                   \tag{8}
\]
Here and below index sums omit endpoints unless specified. We include the calculation since the second identity must keep the interference from two switches.

For fixed mode masses u and \(T-u\) divide out the total power of mode j from the amplitude, and divide by the nonzero leading endpoint and transition multiplier \(L_i L_j h_{ij}z\). For one switch the length factor in either orientation is
\(\exp((\alpha_i-\alpha_j)X z+(C_i-C_j)Y z^2+O(z^3))\).
Terms from the first correction of the transition times \(\Delta X\) vanish by (6): if \(\delta_u\ne0\), the two signed turns are identical by §3, with identical transition in the oriented order. Thus at relative order two the variation from one switch is
\[
           \tfrac12(\alpha_i-\alpha_j)^2\Delta\sum_\pm s_u^\pm(X_u^\pm)^2
                +(C_i-C_j)\Delta\sum_\pm s_u^\pm Y_u^\pm .
\]
Three switches have no variation at this order. For two switches define
\[
 N_v=\sum_{b-a=v}s_a s_b(\Delta X_b-\Delta X_a).
\]
Changing \(b=T-c\) gives
\[
 N_{T-v}=-\sum_{a+c=v}\delta_a x_c=-x_v\sum_{a<v}\delta_a ,
\]
using (7). Also \(N_v=N_{T-v}\) by reflection and \(\delta_v x_v=0\). The j,i,j order contributes \(-C_j N_u\), since the two off-diagonals have opposite signs, the endpoint factor ratio tends to \(\sqrt{C_j/C_i}\), and \(h_{ij}(\alpha_i-\alpha_j)=\sqrt{C_iC_j}\). The i,j,i order contributes \(C_i N_{T-u}\). Adding and subtracting the equations for interchanged i,j with \(C_i\ne C_j\) proves (8).

If \(x\not\equiv0\), suppose b is the earliest \(\delta_b\ne0\). Then \(b<T/2\). Let h be the first nonzero x; by (7) and \(x_b=0\) we have \(h<b\). Put \(v=b+h\), so \(x_v=x_h\ne0\). There is no nonzero \(\delta_j\) strictly between b and v: otherwise \(x_v=x_{v-j}=0\), also by (7). Thus at v the right side of (8) equals \(x_v\delta_b\). On either orientation the true cumulative lengths agree before b, because every segment ending earlier has its slope sum fixed in order. At b, both turn with the same sign; on each orientation \(\Delta X_b^\pm=\pm s_b\delta_b\). Up to and including v every subsequent cut in that orientation has slope variation zero. Therefore at a cut v each cumulative \(\Delta D_v^\pm\) is an integer multiple of \(3\delta_b/2\): the first segment after b cancels the slope change by altering the opposite phase, and later segments are unchanged. Since \(\Delta X_v^\pm=0\), the left side of the second equation of (8) is an integer multiple of \(97\delta_b/3\). It cannot equal \(x_v\delta_b\) with \(0<|x_v|\le2\). This contradiction excludes b. Knowing all slope sums in order gives every true length by successive differences and the common totals. This completes the asymmetric direction case.

## 5. Symmetric directions: a cyclic constraint

Now \(x=0\): the two directions agree under reversal. At every cut \(s_u^+=s_u^-=s_u\). Equations (6),(8) determine the unordered pair of X's and the sum of Y's there, hence the sums of A,D,Z separately. In particular, coordinatewise averaging of the true lengths with their reversal gives the same list on the rival.

Set \(y_u=s_u(X_u^+-X_u^-)\) at cuts and zero elsewhere. Then \(y_{T-u}=-y_u\) and \((y'_u)^2=y_u^2\). The order-six comparison for the three negative modes gives
\[
        \Delta(y_u y_v+y_v y_w+y_w y_u)=0,\qquad
                u,v,w>0,\quad u+v+w=T.                         \tag{9}
\]
Here are details. After the total common sign of the length powers is removed, the contributions that are constant or linear in the true lengths agree: the sum over assignments with fixed masses is unchanged on reversing the lengths because the direction list is symmetric, so every linear part depends only on the symmetric average. At this order, quadratic contributions are possible only for three runs (two switches). For i,j,k with masses u,v,w, divide each such term by the total power of mode j for the expansion of the length factor. This is fixed and has the same constant over j. The two squares from the endpoints in
\[
 \tfrac12\big((\alpha_i-\alpha_j)X_u^+
                +(\alpha_k-\alpha_j)X_w^-\big)^2
\]
agree after including the reversed order by the unordered pairs. In the cross term the two differences cancel the denominators in (4), giving the same multiplier for every order. Pairing the reversed orders and removing the fixed product of sums leaves (9). This works for repeated masses too.

Call a nonzero y of class I or II according as \(y'_u=y_u\) or \(y'_u=-y_u\). Both classes are closed under reflection. If \(i\in{\rm I},j\in{\rm II}\) and \(i+j<T\), then \(i+j\) is in I with value \(y_i\) or in II with value \(y_j\), directly by (9) with third mass \(T-i-j\). Analogous differences follow by reflecting one index.

If both classes occur, orient the rival so the first nonzero y is in I, say at a. Let b be the first II position. Then \(a<b<T/2,\ e=a+b<T\). We have
\[
       e\in{\rm I},\quad y_e=y_a,\qquad
       \text{the only II position before e is b}.               \tag{10}
\]
Indeed for every I position \(j<b\), \(b-j\) is in I with value \(-y_j\), by reflecting j and using the sum rule (or applying (9) at \(j,b-j,T-b\)). The I values before b sum to zero. At \(b<j<e\), if j were in I then \(j-b<a\) would be nonzero; if in II then \(j-a<b\) would be in I, forcing \(b-(j-a)<a\) in I. Neither is possible. Finally e must be in I or II by the sum rule. Write U for y on I and zero elsewhere, V similarly on II. Summing (9) for positive pairs of sum e with third mass \(T-e\) gives
\[
        \sum_{i+j=e} U_i V_j
            = U_e \sum_{j<e} V_j + V_e \sum_{i<e} U_i .
\]
The left side is \(y_a y_b\ne0\), and the last sum on the right vanishes. This proves (10).

## 6. Physical lengths exclude the remaining ambiguity

Use a positive mode and one negative i. Divide by the all-positive assignment. In order two only one contiguous negative interval is possible, by (2),(3). Let \(Z_{\rm tot}\) be the total true length, and introduce polynomials
\[
     P(t)=-\tfrac13+\sum_{u=1}^{T-1}s_u(-3)^{Z_u^+}t^u,\qquad
     Q(t)=-\tfrac13+\sum_{u=1}^{T-1}s_u(-3)^{Z_u^-}t^u
\]
with terms at noncuts omitted. Then
\[
                       P Q\equiv P'Q'\pmod{t^T}.               \tag{11}
\]
In fact at negative mass \(T-u\), \(0<u<T\), multiply the coefficient by \((-3)^{Z_{\rm tot}}\) and divide by \(-C_i/12\). At the left of the interval, a switch contributes the turn sign viewed from the left, with \(-1/3\) for an endpoint. At the right it contributes the sign viewed from the right, again with \(-1/3\) for an endpoint. This gives precisely the convolution coefficient at u. Constants agree directly.

Assume the mixed classes of (10). Before a, orientation asymmetries in X are zero, so both orientations have identical true cumulative lengths there. Before b the true lengths of the original and rival agree in order. At b the two slopes swap, with the earlier segments unchanged between original and rival. From (11) we obtain equal sums of the coefficients of P,Q at b. Since \(Z_b^++Z_b^-\) is fixed as well, their two powers of \(-3\) have equal product, so the true Z values at b also swap: there is a genuine change since the longitudinal slope changes and the prior transverse length is fixed.

For a cut j let \(t_j\) be \(1\) or \(2/3\) according to the phase just completed. The phase is the same viewed from either end. It follows that
\[
 |Z_a^+-Z_a^-|=|y_a|/t_a=:R,\qquad
 |Z_b^+-Z_b^-|=|y_b|/t_b=:S .                                  \tag{12}
\]
The latter equality uses the actual swap and \(\Delta Z_b^+=\Delta X_b^+/t_b\). Moreover at b the transverse cumulative lengths of the original agree between orientations: their difference would otherwise violate the equalities of both X and Z differences with the same longitudinal scaling. Equivalently both phase-length pairs swap at b.

At \(b<j\le e\) every slope agrees **in order** with the rival. For \(b<j<e\) the two slopes on the original are also equal. Thus throughout that open interval the two cumulative phase lengths continue to swap between the words: each new segment is fixed by its desired cumulative slope and the two prior cumulative phase lengths. At e the change in **one** orientation of the cumulative Z relative to its rival has absolute value
\[
       |\Delta Z_e^+|=\tfrac12|y_b|.                             \tag{13}
\]
To see this, after b the first segment cancels the slope change using the other phase, hence changes cumulative Z by
\(\Delta X_b^+(1/t_b-1/t_{\rm next})\); subsequent segment lengths are identical because the ordered slopes agree. Also
\[
    \tfrac12 |(Z_e^+-Z_e^-)+(Z_e^{\prime+}-Z_e^{\prime-})|
                    = |y_e|/t_e=|y_a|/t_e.                     \tag{14}
\]
Indeed the transverse cumulatives at e are still exchanged, so their differences between orientations average to zero over the two words. The ordered slope difference remains the same on both.

Finally use (11) at e. Before e all paired coefficients agree unordered, being exchanged only on \(b\le j<e\); the first orientation difference is at a. In the convolution, a changed coefficient at \(j>b\) meets one strictly below a, which is symmetric; two changed coefficients cannot meet. Consequently
\[
 \tfrac13\left|(-3)^{Z_e^+}+(-3)^{Z_e^-}
                   -(-3)^{Z_e^{\prime+}}-(-3)^{Z_e^{\prime-}}\right|
 =
 \left|(-3)^{Z_a^+}-(-3)^{Z_a^-}\right|
 \left|(-3)^{Z_b^+}-(-3)^{Z_b^-}\right|.                       \tag{15}
\]
The left-hand sum factors because \(Z_e^++Z_e^-=Z_e^{\prime+}+Z_e^{\prime-}\). Explicitly for exponents \(i,j,k,l\) with \(i+j=k+l\),
\(X^i+X^j-X^k-X^l = X^i(1-X^{k-i})(1-X^{l-i})\).
Thus after removing powers of 3, the two positive factors on the left have exponent differences exactly (13),(14), since \(|l-i|=|(i-j)+(k-l)|/2\). Those on the right have differences R,S.

For positive integers m,n the value \(\left|(1-(-3)^m)(1-(-3)^n)\right|\) determines the unordered pair: it lies between \((8/9)^2 3^{m+n}\) and \((4/3)^2 3^{m+n}\), so determines the sum. Then its sign before taking absolute value is known by parity, giving the sum and product of the two signed powers. None of the factors is divisible by three. Equation (15) would therefore require equality of the **products of the two differences**, i.e.
\[
                   \frac{|y_b y_a|}{2t_e}=\frac{|y_a y_b|}{t_a t_b}.
\]
But \(t_a t_b\le1<4/3\le2t_e\). This contradiction excludes mixed classes. A single class, or no nonzero y, gives all slopes in order up to reversal. Successive differences give the true lengths, proving the inverse theorem.
