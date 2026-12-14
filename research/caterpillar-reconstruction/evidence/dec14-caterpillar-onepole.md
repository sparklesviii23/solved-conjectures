# One completely unrestricted degree among arbitrary multiples

Partial result for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Only the ordinary scalar \(F=P_T(q,1)\) is used. No novelty claim is made.

Let \(m=M+1\ge2\) be the number of nonleaf vertices. Along their path \(0,\ldots,M\), put \(b_i=\deg(v_i)-1\ge1\), \(e_i=[i=0]+[i=M]\), \(x_c=q^c,\ W_c=\sum_{d\ne c}x_d\), for \(c=0,1,2,3\). There are \(b_i-1+e_i\) actual leaves at site i. Define
\[
 R=8\cdot3^{m-1},\qquad D=R(15m+8R).
\]

**Theorem.** Let \(K>(6m+6)D\) be an integer. If at most one of the \(b_i\) is not a multiple of K, then \(F\) distinguishes this tree from every other caterpillar. The exceptional site can be anywhere and its positive \(b_i\) is completely unrestricted, even one. The other multiples need not be distinct, nearly equal, or bounded; there is no hypothesis on the rival.

The main new ingredient is the exact inverse below, not the threshold. It allows arbitrary nonnegative weights on the marked path, and arbitrary positive or negative nonzero one-site offsets.

## 1. The span of a signed profile is visible

For an arbitrary **signed integer** profile \(a\) define the rational function
\[
  C_a=\sum_{X\ {\rm proper}}\prod_{i=0}^M x_{X_i}W_{X_i}^{a_i-1+e_i}.
\]
For \(a\ne0\), let d be the distance along the path between the first and last nonzero entries, and put \(r=\sum a_i\). At \(q=1+3z\), the 3-adic content exponent of \(C_a\) is **exactly \(r+1-d\)**. For \(a=0\) it is 1.

Here content means the least 3-adic valuation of coefficients of the formal series at \(z=0\). To see the assertion put
\[
 Z=\sum_c x_c W_c,\qquad \pi_c=x_c W_c/Z,\qquad
 T_{cd}=[d\ne c]x_d/W_c .
\]
For real \(q>0\) these are the stationary distribution and transition matrix of a reversible chain. Cancellation gives
\[
 C_a/Z=\mathbb E\prod_i W_{X_i}^{a_i}.
\]
Thus \(C_0=Z=2q(1+q^2)(1+q+q^2)\), of content 1, and zeros at either end can be removed. For a single nonzero site, \(C_a=\sum x_c W_c^{r+1}\), of content \(r+1\) since the endpoint units reduce at \(z=0\) to 1 and there are four colors.

For \(d\ge1\), on the trimmed path divide every W by 3, factoring out \(3^{r+1-d}\). Even negative powers are integral after the division, since \(W_c/3\) has constant term 1. Modulo 3 the weights are \(1,(1-z)^{l_i},(1+z)^{l_i},1\) for \(l_i=a_i-1+e_i\) using the trimmed endpoints. The content calculation of dec14-caterpillar-five.md §1 applies: with \(A_i=(1-z)^{l_i}-1,\ B_i=(1+z)^{l_i}-1\) the result is
\[
 (A_d,B_d)\left(\prod_{j=d-1,\ldots,1}
      \begin{pmatrix}-1&B_j\\ A_j&-1\end{pmatrix}\right)(B_0,A_0)^\top.
\]
For every nonzero signed exponent t the two deviations \((1\pm z)^t-1\) have opposite nonzero leading coefficients in degree \(3^{v_3(t)}\) by Frobenius. Both endpoint exponents are nonzero. Thus their lowest contraction is nonzero, since each intermediate matrix has constant term \(-I\). This proves the formula for signed profiles.

## 2. An inverse with one defect, no threshold

For a marked site h and nonzero signed integer r define
\[
 \Phi_{w,h,r}(y)=
        Z\,\mathbb E\left[W_{X_h}^{r}\prod_{i=0}^M y_{X_i}^{w_i}\right],
\]
with \(w_i>0\) integers except possibly \(w_h=0\). Suppose that \(\Phi_{w,h,r}=\Phi_{w',h',r}\) as rational polynomials in q and four independent y's with the same M. Then \((w,h)\) and \((w',h')\) agree up to simultaneous reversal.

For now write \(\lambda\ne1\) for a nonconstant algebraic eigenvalue of T, with eigenfunction \(f\). These will be specified below. Put
\[
 J=\sum_c x_c W_c^{r+1}f_c,\qquad
 A_i=\sum_c x_c W_c f_c^2(T^i W^r)_c ,
\]
where \(W^r\) is componentwise. First choose an eigenpair with \(J\ne0\). Taking a derivative with \(y_c=\exp(t f_c)\) at \(t=0\) gives
\[
                     J\sum_i w_i\lambda^{|i-h|}.
\]
The degree of this polynomial in the transcendental \(\lambda\), after dividing off J, is \(\max(h,M-h)\) by the positivity away from h. Thus h is recovered up to reversal, as are \(w_h\) and all sums \(w_{h-i}+w_{h+i}\), with out-of-range values padded by zero. Align the two h's.

Write \(b_i^*=w_{h-i}-w_{h+i}\) for \(i\ge1\), similarly \({b_i^*}'\). Take a second derivative, now with any eigenpair. For two positive distances \(i\le j\), the coefficient moment of two marks on the same side of h is \(\lambda^{j-i}A_i\) by conditional expectation and reversibility. On opposite sides it is \(\lambda^{i+j}A_0\) by conditional independence. The terms at h or involving only the recovered sums cancel. Thus
\[
 0=\sum_{i,j\ge1}(b_i^*-{b_i^*}')(b_j^*+{b_j^*}')
      \lambda^{|i-j|}(A_{\min(i,j)}-\lambda^{2\min(i,j)} A_0).       \tag{1}
\]
An overall nonzero factor has been dropped, and symmetry used.

We show that at a suitable place a local parameter \(\epsilon\) can be chosen so that \(\lambda\) has a simple pole, \(A_0\ne0\), and
\[
                1-\frac{A_i}{\lambda^{2i}A_0}
              \text{ has nonzero finite limit for every } i\ge1.      \tag{2}
\]
If neither factor vector in (1) were zero, take the largest index supported by each. The resulting ordered pair has strictly largest \(i+j\), hence its term has unique lowest order after division by \(A_0\), a contradiction. Thus the two difference vectors agree up to simultaneous sign; this proves the inverse.

### Eigenpairs and poles

Use
\[
        f_c=\frac1{x_c+\lambda W_c},\qquad
                  \sum_c\frac{x_c}{x_c+\lambda W_c}=1.              \tag{3}
\]
The equation implies \(Tf=\lambda f\). The substitutions below produce simple roots of the rescaled equation, hence honest algebraic branches by the implicit function theorem. All spectral identities can be taken in these complex germs; the original polynomial identities hold rationally. Poles ensure nonconstant eigenvalues.

**For \(r\le1,\ r\ne0\).** Let \(\omega\) be a primitive cube root of unity, \(q\to\omega\), \(\epsilon=W_3=1+q+q^2,\ W_0=q\epsilon\). Substitute \(\lambda=l/\epsilon\) in (3). The limiting equation is
\(1/(1+l\omega)+1/(1+l)=1\), equivalently \(l^2=\omega^2\). Take the simple solution \(l\to\omega\). Then
\(f_0\to-\omega^2,\ f_3\to-\omega,\ f_1,f_2=O(\epsilon)\).

For \(r<0\), \(J\) has leading factor \(\epsilon^{r+1}f_0(\omega)(\omega^{r+1}+\omega^2)\), nonzero; likewise \(A_0\) has leading factor \(\epsilon^{r+1}f_0(\omega)^2(\omega^{r+1}+\omega)\). The matrix T has entries \(O(\epsilon^{-1})\), the weights \(x_c W_cf_c^2\) are \(O(\epsilon)\), so \(A_i=O(\epsilon^{r+1-i})\). This implies (2).

For \(r=1\), \(J=Z/(\lambda-1)\ne0\). Indeed with \(S=\sum x\), \((\lambda-1)J=Z-S\sum_c x_c W_c f_c\) and the last sum vanishes by stationarity. For \(A_0/\epsilon^2\) the endpoints contribute \((\omega^2+\omega)f_0(\omega)^2=-\omega\); the other colors contribute \((\omega+\omega^2)/\omega^2=-\omega\). Thus \(A_0\sim -2\omega\epsilon^2\). Since \(TW=Z/W-x\) componentwise and \(Z=O(\epsilon)\), this vector is bounded. Therefore \(A_i=O(\epsilon^{2-i})\) for \(i\ge1\), proving (2).

**For \(r\ge2\).** Let \(\tau>1\) be the real root of \(\tau^3=\tau^2+1\). Take \(q\to-\tau\) and set \(\epsilon^2=W_1=1+q^2+q^3\), which has a simple zero. Write
\[
 M_k=\left.\sum_{c\ne1}x_c W_c^k\right|_{q=-\tau},\qquad
 N_k=\left.\sum_{c\ne1}x_c^2 W_c^k\right|_{q=-\tau}.
\]
Put \(\gamma=\tau(\tau-1)=1/\tau\). Direct substitution gives
\[
 \frac{M_k}{(1+\tau)^k}=(-1)^k(1+\tau^{k+2})-\tau^3\gamma^k,\qquad
 \frac{N_k}{(1+\tau)^k}=(-1)^k(1+\tau^{k+4})+\tau^6\gamma^k.
\]
Indeed \(W_0=-(1+\tau), W_2=-\tau(1+\tau), W_3=\gamma(1+\tau)\). In particular \(M_{-1}<0\), and \(M_k,N_k\ne0\) for all \(k\ge1\). For the last assertion use \(k+2>3-k\) when \(k\ge1\), and \(k+4\ge6-k\) when \(k\ge1\); equality in the latter still leaves the unit term.

Substituting \(\lambda=l/\epsilon\) in (3), subtract 1 and divide by \(\epsilon\). The limit is \(-l/x_1+M_{-1}/l\) with \(x_1=-\tau\). Choose either simple nonzero root \(l_0\). Then \(f_1\to1/x_1\) and \(f_c\sim\epsilon/(l_0 W_c)\) otherwise. It follows that
\[
 J\sim\epsilon M_r/l_0,\quad
 A_0\sim\epsilon^2 M_{r-1}/l_0^2,\qquad
 A_1\to M_r/x_1 .
\]
As \(W_c=x_1-x_c\) at the limit, \(A_1-\lambda^2 A_0\to-N_{r-1}/x_1\ne0\). In any i-step product of T, the only singular departures are from state 1, each of order at worst \(\epsilon^{-2}\), and two such departures cannot be consecutive. All \(x_cW_cf_c^2=O(\epsilon^2)\), so \(A_i=O(\epsilon^{2-2\lceil i/2\rceil})\). For \(i\ge2\) this is of strictly higher order than \(\lambda^{2i}A_0\), completing (2).

## 3. From the scalar to a one-defect inverse

For the case with no exception use dec14-caterpillar-scale.md §1b and §§2–4; its separation step needs only that \(4mD+2D<K\) to identify the grouped coordinates. Here are the details for the new case. Suppose there is exactly one exception h. Write
\[
 b_i=K w_i+r[i=h],\qquad 0<|r|\le K/2.
\]
The grouped variables y will stand for the weights w. On the rival write primes; the number m is common by the content rule (or §1 above for the actual positive profiles), and the totals \(\sum b_i\) agree by \(F(1)\).

Use the Wronskian argument in dec14-caterpillar-separation.md §1. In brief, after clearing a common denominator the list of R path-coloring terms, indexed on both sides, partitions into components of minimal linear dependences. Equality holds in each component, which contains terms from both sides by positivity. For any two terms in one component and any color, their sums of **actual b entries** over sites of that color differ by at most \(2D\). These are statements about the color sums of individual terms and do not presume matched colorings. Every singleton can be a whole color class, since the remaining vertices can be colored with two other colors. Two prescribed different sites can even be two different singleton classes simultaneously, using the remaining two colors outside.

**Small residue, \(|r|\le4D\).** The singleton property gives
\(b'_i=K w'_i+\delta_i\), with \(w'_i\ge0\) integral and \(|\delta_i|\le6D\), by rounding. In any comparison in a component, corresponding w sums match exactly because their difference times K has absolute value \(\le6mD+4D+2D<K\). Hence \(\sum\delta_i=r\), and summing by those common w counts yields
\[
 \Phi_{w,h,r}(y)=
 Z\,\mathbb E\left[\prod_i W_{X_i}^{\delta_i} y_{X_i}^{w'_i}\right].
\]
At \(y=\mathbf1\), §1 forces the rival deviations to be supported on just one site \(h'\); thus \(\delta_{h'}=r\). Every other \(w'_i\) is positive by positivity of \(b'_i\). Apply §2.

**Large residue, \(|r|>4D\).** The two bands of radius \(2D\) about \(0,r\) modulo K are disjoint. Every rival singleton lies in one of these, so can be written
\(b'_i=K w'_i + r e'_i+\delta_i\)
with \(e'_i\in\{0,1\}\), \(|\delta_i|\le2D\), \(w'_i\ge0\). There cannot be two sites with \(e'_i=1\), as assigning them two different singleton colors would require two different colors at the original defect.

We also need existence of such a site, which does not follow merely by adding up the bounded singleton errors. Here is the additive argument. For each independent set I of the rival, make I a color class and define \(e'(I)\in\{0,1\}\) by its band, a well-defined function of its sum \(b'(I)\). It equals the original defect flag for that color in every comparison of the component. Therefore on every rival coloring the four flags add to one. Given an independent set \(I=I_1\sqcup I_2\), color the outside with colors 2,3 and compare assigning I to color 0 against assigning the pieces to 0,1. Since \(e'(\varnothing)=0\), the resulting flag totals imply additivity. Consequently \(e'(I)=\sum_{i\in I}e'_i\), and exactly one \(e'_i\) equals 1; denote that site by \(h'\).

The flags now match termwise within a component and the color sums of w match exactly since \(2mD+2D<K\). Thus \(\sum\delta_i=0\). One may replace the common factor \(W_{X_h}^r\) (or \(W_{X_{h'}}^r\)) in each grouped term by \(W_{X_h}^t\) for **any** integer t. After replacing it by 1 and setting \(y=\mathbf1\), equality gives \(C_0=C_\delta\). The total zero and the signed span formula §1 imply \(\delta=0\). Reweight the defect instead with \(t=1\), to obtain \(\Phi_{w,h,1}=\Phi_{w',h',1}\), and apply §2. Restoration of the original residue gives the desired isomorphism.

The small-residue case requires no artificial nonnegative assumption on the rational intermediate leaf exponents. All formal expressions and derivatives used above are identities over characteristic zero.

## Scope and replay

The condition on K depends only on m, not on the magnitudes of the other entries or of the exceptional site. Arbitrary small **or** large actual entries at more than one incompatible residue are not covered. Companion dec14-caterpillar-onepole.py tests the signed content coefficients, first/second derivative formulas against direct path assignments and the two possible local pole regimes. The tests are supplementary.
